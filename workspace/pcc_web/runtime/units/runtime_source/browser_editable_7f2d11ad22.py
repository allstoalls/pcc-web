# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6564697461626c655f7473_s506f696e745f33373932"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_offset_c1d60fe581(self):
        return self._cell(1)

class Type_t2p_rt_browser_editable_ts_Edit_3836____f68bd52e96(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6564697461626c655f7473_s456469745f33383336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

    @property
    def _slot_lost_76f75e6129(self):
        return self._cell(2)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(3)

    @property
    def _slot_added_279b8a60f4(self):
        return self._cell(4)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(5)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(6)

class Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6564697461626c655f7473_s486973746f727943656c6c5f33393439"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_edits_9af489b54b(self):
        return self._cell(0)

class Type_t2p_rt_browser_editable_ts_Span_3986____9992db6c9e(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6564697461626c655f7473_s5370616e5f33393836"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(0)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(1)

    @property
    def _slot_fixed_992a93455c(self):
        return self._cell(2)

    @property
    def _slot_cursor_46a4eebd20(self):
        return self._cell(3)

class Type_t2p_rt_browser_editable_ts_SelectionStat_46bc2071fd(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6564697461626c655f7473_s53656c656374696f6e53746174655f34303537"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(0)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(1)

    @property
    def _slot_frozen_ffb304816a(self):
        return self._cell(2)

    @property
    def _slot_ranges_47da8304ae(self):
        return self._cell(3)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(4)

    @property
    def _slot_direction_93c4abe27c(self):
        return self._cell(5)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(6)

    @property
    def _slot_tail_0c62f876ef(self):
        return self._cell(7)

    @property
    def _slot_observing_a08c21fc7b(self):
        return self._cell(8)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(9)

_linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590 = False
def fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_index_1054____5590998590"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_index_1054____5590998590 = True
    try:
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_3, value_4, "Element", True)
        local_t2p_l2_2f5406a576_5 = value_5
        value_7 = local_t2p_l0_f2d30b3280_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l2_2f5406a576_5
        value_11 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_9, value_10, True)
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
        value_14 = value_13 != "http://www.w3.org/1999/xhtml"
        if value_14:
            value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            value_16 = -(1.0)
            return value_16
        else:
            pass
        value_17 = local_t2p_l2_2f5406a576_5
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7 = False
def fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7 = True
    try:
        value_3 = local_t2p_l3_4724bf89c3_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l4_683efe3e44_1
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_5, value_6, "contenteditable", True)
        local_t2p_l5_b0cb50bf84_7 = value_7
        value_9 = local_t2p_l5_b0cb50bf84_7
        value_10 = value_9.tag
        value_11 = value_10 != 4
        if value_11:
            return "inherit"
        else:
            pass
        value_12 = local_t2p_l5_b0cb50bf84_7
        if value_12.tag != 4:
            raise PortableFault(1, None)
        value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
        value_14 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_13, True)
        local_t2p_l6_67104717c4_14 = value_14
        value_16 = local_t2p_l6_67104717c4_14
        value_17 = value_16 == ""
        value_18 = value_17
        if not value_17:
            value_19 = local_t2p_l6_67104717c4_14
            value_20 = value_19 == "true"
            value_18 = value_20
        if value_18:
            value_21 = "true"
        else:
            value_22 = local_t2p_l6_67104717c4_14
            value_23 = value_22 == "false"
            if value_23:
                value_24 = "false"
            else:
                value_25 = local_t2p_l6_67104717c4_14
                value_26 = value_25 == "plaintext-only"
                if value_26:
                    value_28 = local_t2p_l6_67104717c4_14
                    value_27 = value_28
                else:
                    value_27 = "inherit"
                value_24 = value_27
            value_21 = value_24
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_b643344890 = True
    try:
        value_3 = local_t2p_l7_cf2c831fd4_0
        value_4 = local_t2p_l8_73d7c64049_1
        value_5 = fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa(state, value_3, value_4, True)
        value_6 = local_t2p_l7_cf2c831fd4_0
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_6, "HTMLElement", True, True)
        local_t2p_l9_48b1474cb7_7 = value_7
        value_9 = local_t2p_l9_48b1474cb7_7
        value_10 = local_t2p_l7_cf2c831fd4_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_9, "HTMLElement.prototype", "contentEditable", "get", value_15, True)
        value_17 = local_t2p_l9_48b1474cb7_7
        value_18 = local_t2p_l7_cf2c831fd4_0
        value_19 = _Cell(value_18)
        def value_20(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                return value_20(value_22)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e), (state, capture0,))
        value_23 = value_20(value_19)
        value_24 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_17, "HTMLElement.prototype", "contentEditable", "set", value_23, True)
        value_25 = local_t2p_l9_48b1474cb7_7
        value_26 = local_t2p_l7_cf2c831fd4_0
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96), (state, capture0,))
        value_31 = value_28(value_27)
        value_32 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_25, "HTMLElement.prototype", "isContentEditable", "get", value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7 = False
def fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, local_t2p_l10_bfb1783f2d_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    global _linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_2 = _Cell(value_2)
        value_4 = local_t2p_l11_3de17e38ad_2
        value_5 = value_4
        local_t2p_l12_ce5cecb714_5 = value_5
        value_7 = state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = local_t2p_l10_bfb1783f2d_0
        value_9 = local_t2p_l12_ce5cecb714_5
        if not isinstance(value_7, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_7.check(state._heap, value_8, 1, "t2p: invalid weak-table handle")
        value_10 = value_7.entries.get(id(value_8))
        if value_10 is None:
            value_11 = value_9
        else:
            value_11 = value_10[1]
        value_12 = value_11
        local_t2p_l13_7c5e0b83ce_12 = value_12
        value_14 = local_t2p_l13_7c5e0b83ce_12
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 == 0.0
        if value_19:
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document selection is unavailable", True)
        else:
            pass
        value_21 = local_t2p_l13_7c5e0b83ce_12
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = 0.0
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        if value_24 < 0 or value_24 >= len(value_22.cells):
            raise PortableFault(1, None)
        value_25 = value_22.cells[value_24]
        value_25 = value_25._value if not value_25._state else value_25.get()
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59 = False
def fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59 = True
    try:
        value_3 = local_t2p_l14_1e0578a88a_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l15_c11a0aeb31_1
        value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_6, True)
        local_t2p_l16_0ee134e0ea_7 = value_7
        value_9 = local_t2p_l16_0ee134e0ea_7
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = value_11 == "#text"
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l16_0ee134e0ea_7
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            value_17 = value_16 == "#comment"
            value_13 = value_17
        if value_13:
            value_19 = local_t2p_l16_0ee134e0ea_7
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
            value_22 = len(value_21.encode('utf-16-le')) // 2
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_18 = value_24
        else:
            value_25 = local_t2p_l16_0ee134e0ea_7
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = len(value_28.cells)
            value_30 = int(value_29) & ((1 << 64) - 1)
            value_31 = float(value_30)
            value_18 = value_31
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531 = False
def fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531 = True
    try:
        value_5 = local_t2p_l19_4c1a73dcb3_2
        value_6 = local_t2p_l17_abcbcd630c_0
        value_7 = local_t2p_l18_8601e4b9fd_1
        value_8 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_6, value_7, True)
        value_9 = value_5 > value_8
        if value_9:
            value_10 = local_t2p_l17_abcbcd630c_0
            value_11 = local_t2p_l20_414de710bd_3
            value_12 = value_11 + "There is no child at offset "
            value_13 = local_t2p_l19_4c1a73dcb3_2
            local_t2p_l21_5df930dc86_13 = value_13
            value_15 = local_t2p_l21_5df930dc86_13
            value_16 = value_15 == 0.0
            if value_16:
                value_17 = "0"
            else:
                value_18 = local_t2p_l21_5df930dc86_13
                value_19 = _t2p_float_text(value_18, 64, "Decimal")
                value_17 = value_19
            value_20 = value_17
            value_21 = value_12 + value_20
            value_22 = value_21 + "."
            value_23 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_10, "IndexSizeError", value_22, True)
            raise _Thrown("_exception_e18b50ad06c684", value_23, True)
        else:
            pass
        value_24 = local_t2p_l18_8601e4b9fd_1
        value_25 = local_t2p_l19_4c1a73dcb3_2
        value_26 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_24, value_25)
        local_t2p_l22_ac72df1520_26 = _Cell(value_26)
        value_28 = local_t2p_l22_ac72df1520_26
        value_29 = value_28
        raise _Return(value_29)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc = False
def fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l25_e68f9c066f_3 = _Cell(value_3)
        value_5 = local_t2p_l25_e68f9c066f_3
        value_6 = value_5
        local_t2p_l26_3953cfda15_6 = value_6
        value_8 = local_t2p_l24_80c640f929_1
        local_t2p_l27_bbe1d21ecf_8 = value_8
        while True:
            value_10 = local_t2p_l27_bbe1d21ecf_8
            value_11 = value_10 >= 0.0
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l26_3953cfda15_6
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l27_bbe1d21ecf_8
                value_16 = value_14.capacity
                try:
                    value_14.cells.append(_Cell(value_15))
                    value_17 = len(value_14.cells)
                    value_14.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_14.capacity != value_16:
                        value_14.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_18 = local_t2p_l23_70c7383ef8_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = local_t2p_l27_bbe1d21ecf_8
                value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_20, value_21, True)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[5].get() if value_23._addressed & (1 << 5) else value_23._fields[5])
                local_t2p_l27_bbe1d21ecf_8 = value_24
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
        value_25 = local_t2p_l26_3953cfda15_6
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7 = False
def fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7 = True
    try:
        value_4 = local_t2p_l28_fa5f01525c_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l29_4c5d1997b2_1
        value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_6, value_7, True)
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        local_t2p_l31_c45a39a612_10 = value_10
        local_t2p_l32_adacdc6612_11 = 0.0
        while True:
            value_13 = local_t2p_l32_adacdc6612_11
            value_14 = local_t2p_l31_c45a39a612_10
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
                value_21 = local_t2p_l31_c45a39a612_10
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = local_t2p_l32_adacdc6612_11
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
                value_27 = local_t2p_l30_f4b3324412_2
                value_28 = value_26 == value_27
                if value_28:
                    value_29 = local_t2p_l32_adacdc6612_11
                    return value_29
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l32_adacdc6612_11
                value_31 = value_30 + 1.0
                local_t2p_l32_adacdc6612_11 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid range ancestry", True)
        value_33 = -(1.0)
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_same_5416____03332ae093"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
    _leaf_result = None
    value_3 = local_t2p_l33_2273933e52_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
    value_6 = local_t2p_l34_ff37ecc8ca_1
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6._value if not value_6._state else value_6.get()
    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
    value_9 = value_5 == value_8
    value_10 = value_9
    if value_9:
        value_11 = local_t2p_l33_2273933e52_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = local_t2p_l34_ff37ecc8ca_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        value_17 = value_13 == value_16
        value_10 = value_17
    _leaf_result = value_10
    return _leaf_result

def fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c"
    if not _by_value:
        local_t2p_l35_b2aa569bbd_0 = local_t2p_l35_b2aa569bbd_0._value if not local_t2p_l35_b2aa569bbd_0._state else local_t2p_l35_b2aa569bbd_0.get()
        local_t2p_l36_817f2a98e4_1 = local_t2p_l36_817f2a98e4_1._value if not local_t2p_l36_817f2a98e4_1._state else local_t2p_l36_817f2a98e4_1.get()
        local_t2p_l37_91a9f6584d_2 = local_t2p_l37_91a9f6584d_2._value if not local_t2p_l37_91a9f6584d_2._state else local_t2p_l37_91a9f6584d_2.get()
    try:
        value_4 = local_t2p_l35_b2aa569bbd_0
        value_5 = local_t2p_l36_817f2a98e4_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_4, value_7, True)
        local_t2p_l38_1ba6fabe56_8 = value_8
        value_10 = local_t2p_l35_b2aa569bbd_0
        value_11 = local_t2p_l37_91a9f6584d_2
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_10, value_13, True)
        local_t2p_l39_f5e4bdac94_14 = value_14
        value_16 = local_t2p_l38_1ba6fabe56_8
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = len(value_17.cells)
        value_19 = int(value_18) & ((1 << 64) - 1)
        value_20 = float(value_19)
        value_21 = value_20 - 1.0
        local_t2p_l40_8779ef86a9_21 = value_21
        value_23 = local_t2p_l39_f5e4bdac94_14
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = len(value_24.cells)
        value_26 = int(value_25) & ((1 << 64) - 1)
        value_27 = float(value_26)
        value_28 = value_27 - 1.0
        local_t2p_l41_2e65edf862_28 = value_28
        value_30 = -(1.0)
        local_t2p_l42_cf6373f4d7_30 = value_30
        while True:
            value_32 = local_t2p_l40_8779ef86a9_21
            value_33 = value_32 >= 0.0
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l41_2e65edf862_28
                value_36 = value_35 >= 0.0
                value_34 = value_36
            value_37 = value_34
            if value_34:
                value_38 = local_t2p_l38_1ba6fabe56_8
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l40_8779ef86a9_21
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
                value_44 = local_t2p_l39_f5e4bdac94_14
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = local_t2p_l41_2e65edf862_28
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
                value_50 = value_43 == value_49
                value_37 = value_50
            value_51 = value_37
            if not value_51:
                break
            try:
                value_52 = local_t2p_l38_1ba6fabe56_8
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l40_8779ef86a9_21
                value_55 = value_54
                if math.isnan(value_55):
                    value_55 = 0
                elif math.isinf(value_55):
                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                else:
                    value_55 = int(value_55)
                value_56 = int(value_55) & ((1 << 64) - 1)
                if value_56 < 0 or value_56 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_57 = value_53.cells[value_56]
                value_57 = value_57._value if not value_57._state else value_57.get()
                local_t2p_l42_cf6373f4d7_30 = value_57
                value_58 = local_t2p_l40_8779ef86a9_21
                value_59 = value_58 - 1.0
                local_t2p_l40_8779ef86a9_21 = value_59
                value_60 = local_t2p_l41_2e65edf862_28
                value_61 = value_60 - 1.0
                local_t2p_l41_2e65edf862_28 = value_61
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
        value_62 = local_t2p_l42_cf6373f4d7_30
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
    try:
        value_4 = local_t2p_l44_98e87f3811_1
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l45_43479e4ff3_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = value_6 == value_9
        if value_10:
            value_11 = local_t2p_l44_98e87f3811_1
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
            value_14 = local_t2p_l45_43479e4ff3_2
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            value_17 = value_13 < value_16
            return value_17
        else:
            pass
        value_18 = local_t2p_l43_afdf41e8b9_0
        value_19 = local_t2p_l44_98e87f3811_1
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
        value_22 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_18, value_21, True)
        local_t2p_l46_1d7e83e9bb_22 = value_22
        value_24 = local_t2p_l43_afdf41e8b9_0
        value_25 = local_t2p_l45_43479e4ff3_2
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
        value_28 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_24, value_27, True)
        local_t2p_l47_e24738c294_28 = value_28
        value_30 = local_t2p_l46_1d7e83e9bb_22
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = len(value_31.cells)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = float(value_33)
        value_35 = value_34 - 1.0
        local_t2p_l48_6e13c3f6c3_35 = value_35
        value_37 = local_t2p_l47_e24738c294_28
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = len(value_38.cells)
        value_40 = int(value_39) & ((1 << 64) - 1)
        value_41 = float(value_40)
        value_42 = value_41 - 1.0
        local_t2p_l49_dfa465f779_42 = value_42
        value_44 = -(1.0)
        local_t2p_l50_a93244f920_44 = value_44
        while True:
            value_46 = local_t2p_l48_6e13c3f6c3_35
            value_47 = value_46 >= 0.0
            value_48 = value_47
            if value_47:
                value_49 = local_t2p_l49_dfa465f779_42
                value_50 = value_49 >= 0.0
                value_48 = value_50
            value_51 = value_48
            if value_48:
                value_52 = local_t2p_l46_1d7e83e9bb_22
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l48_6e13c3f6c3_35
                value_55 = value_54
                if math.isnan(value_55):
                    value_55 = 0
                elif math.isinf(value_55):
                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                else:
                    value_55 = int(value_55)
                value_56 = int(value_55) & ((1 << 64) - 1)
                if value_56 < 0 or value_56 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_57 = value_53.cells[value_56]
                value_57 = value_57._value if not value_57._state else value_57.get()
                value_58 = local_t2p_l47_e24738c294_28
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = local_t2p_l49_dfa465f779_42
                value_61 = value_60
                if math.isnan(value_61):
                    value_61 = 0
                elif math.isinf(value_61):
                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                else:
                    value_61 = int(value_61)
                value_62 = int(value_61) & ((1 << 64) - 1)
                if value_62 < 0 or value_62 >= len(value_59.cells):
                    raise PortableFault(1, None)
                value_63 = value_59.cells[value_62]
                value_63 = value_63._value if not value_63._state else value_63.get()
                value_64 = value_57 == value_63
                value_51 = value_64
            value_65 = value_51
            if not value_65:
                break
            try:
                value_66 = local_t2p_l46_1d7e83e9bb_22
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = local_t2p_l48_6e13c3f6c3_35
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
                local_t2p_l50_a93244f920_44 = value_71
                value_72 = local_t2p_l48_6e13c3f6c3_35
                value_73 = value_72 - 1.0
                local_t2p_l48_6e13c3f6c3_35 = value_73
                value_74 = local_t2p_l49_dfa465f779_42
                value_75 = value_74 - 1.0
                local_t2p_l49_dfa465f779_42 = value_75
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
        value_76 = local_t2p_l50_a93244f920_44
        value_77 = value_76 < 0.0
        if value_77:
            return False
        else:
            pass
        value_78 = local_t2p_l48_6e13c3f6c3_35
        value_79 = value_78 < 0.0
        if value_79:
            value_80 = local_t2p_l44_98e87f3811_1
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
            value_83 = local_t2p_l43_afdf41e8b9_0
            value_84 = local_t2p_l50_a93244f920_44
            value_85 = local_t2p_l47_e24738c294_28
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = local_t2p_l49_dfa465f779_42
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
            value_91 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_83, value_84, value_90, True)
            value_92 = value_82 <= value_91
            return value_92
        else:
            pass
        value_93 = local_t2p_l49_dfa465f779_42
        value_94 = value_93 < 0.0
        if value_94:
            value_95 = local_t2p_l43_afdf41e8b9_0
            value_96 = local_t2p_l50_a93244f920_44
            value_97 = local_t2p_l46_1d7e83e9bb_22
            if value_97 is None:
                raise PortableFault(1, None)
            value_98 = value_97._value if not value_97._state else value_97.get()
            value_99 = local_t2p_l48_6e13c3f6c3_35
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
            value_103 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_95, value_96, value_102, True)
            value_104 = local_t2p_l45_43479e4ff3_2
            if value_104 is None:
                raise PortableFault(1, None)
            value_105 = value_104._value if not value_104._state else value_104.get()
            value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
            value_107 = value_103 < value_106
            return value_107
        else:
            pass
        value_108 = local_t2p_l43_afdf41e8b9_0
        value_109 = local_t2p_l50_a93244f920_44
        value_110 = local_t2p_l46_1d7e83e9bb_22
        if value_110 is None:
            raise PortableFault(1, None)
        value_111 = value_110._value if not value_110._state else value_110.get()
        value_112 = local_t2p_l48_6e13c3f6c3_35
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
        value_116 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_108, value_109, value_115, True)
        value_117 = local_t2p_l43_afdf41e8b9_0
        value_118 = local_t2p_l50_a93244f920_44
        value_119 = local_t2p_l47_e24738c294_28
        if value_119 is None:
            raise PortableFault(1, None)
        value_120 = value_119._value if not value_119._state else value_119.get()
        value_121 = local_t2p_l49_dfa465f779_42
        value_122 = value_121
        if math.isnan(value_122):
            value_122 = 0
        elif math.isinf(value_122):
            value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
        else:
            value_122 = int(value_122)
        value_123 = int(value_122) & ((1 << 64) - 1)
        if value_123 < 0 or value_123 >= len(value_120.cells):
            raise PortableFault(1, None)
        value_124 = value_120.cells[value_123]
        value_124 = value_124._value if not value_124._state else value_124.get()
        value_125 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_117, value_118, value_124, True)
        value_126 = value_116 < value_125
        return value_126
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
    try:
        value_3 = local_t2p_l51_495981ac44_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l52_4223434bf1_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = value_5 == value_8
        if value_9:
            value_10 = local_t2p_l52_4223434bf1_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
            if value_12:
                value_13 = local_t2p_l51_495981ac44_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_15, 0.0)
                local_t2p_l53_5fc9cb59f5_16 = _Cell(value_16)
                value_18 = local_t2p_l53_5fc9cb59f5_16
                value_19 = value_18
                return value_19
            else:
                pass
            value_20 = local_t2p_l51_495981ac44_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
            value_23 = local_t2p_l52_4223434bf1_1
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
            value_26 = value_22 <= value_25
            if value_26:
                value_27 = local_t2p_l51_495981ac44_0
                return value_27
            else:
                pass
            value_28 = local_t2p_l51_495981ac44_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            value_31 = local_t2p_l52_4223434bf1_1
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
            value_34 = local_t2p_l52_4223434bf1_1
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
            value_37 = value_33 + value_36
            value_38 = value_30 <= value_37
            if value_38:
                value_39 = local_t2p_l51_495981ac44_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                value_42 = local_t2p_l52_4223434bf1_1
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                value_45 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_41, value_44)
                local_t2p_l54_0591951947_45 = _Cell(value_45)
                value_47 = local_t2p_l54_0591951947_45
                value_48 = value_47
                return value_48
            else:
                pass
            value_49 = local_t2p_l51_495981ac44_0
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
            value_52 = local_t2p_l51_495981ac44_0
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
            value_55 = local_t2p_l52_4223434bf1_1
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = (value_56._fields[3].get() if value_56._addressed & (1 << 3) else value_56._fields[3])
            value_58 = value_54 - value_57
            value_59 = local_t2p_l52_4223434bf1_1
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
            value_62 = value_58 + value_61
            value_63 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_51, value_62)
            local_t2p_l55_88de113ff7_63 = _Cell(value_63)
            value_65 = local_t2p_l55_88de113ff7_63
            value_66 = value_65
            return value_66
        else:
            pass
        local_t2p_l56_3eec12e389_66 = 0.0
        while True:
            value_68 = local_t2p_l56_3eec12e389_66
            value_69 = local_t2p_l52_4223434bf1_1
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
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
                value_78 = local_t2p_l51_495981ac44_0
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                value_81 = local_t2p_l52_4223434bf1_1
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = local_t2p_l56_3eec12e389_66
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
                value_89 = value_80 == value_88
                if value_89:
                    value_90 = local_t2p_l52_4223434bf1_1
                    if value_90 is None:
                        raise PortableFault(1, None)
                    value_91 = value_90._value if not value_90._state else value_90.get()
                    value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                    value_93 = local_t2p_l52_4223434bf1_1
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                    value_96 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_92, value_95)
                    local_t2p_l57_b6d032597d_96 = _Cell(value_96)
                    value_98 = local_t2p_l57_b6d032597d_96
                    value_99 = value_98
                    return value_99
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_100 = local_t2p_l56_3eec12e389_66
                value_101 = value_100 + 1.0
                local_t2p_l56_3eec12e389_66 = value_101
            except _Continue:
                continue
            except _Break:
                break
        value_102 = local_t2p_l51_495981ac44_0
        return value_102
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb = False
def fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
        local_t2p_l59_1390630493_1 = local_t2p_l59_1390630493_1._value if not local_t2p_l59_1390630493_1._state else local_t2p_l59_1390630493_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l60_9f8a8b22eb_3 = _Cell(value_3)
        value_5 = local_t2p_l60_9f8a8b22eb_3
        value_6 = value_5
        local_t2p_l61_2f58a2b6a6_6 = value_6
        value_8 = local_t2p_l59_1390630493_1
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_12 = local_t2p_l58_6c79e4146d_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
            value_15 = local_t2p_l59_1390630493_1
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = local_t2p_l61_2f58a2b6a6_6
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
            value_21 = local_t2p_l61_2f58a2b6a6_6
            value_11 = value_21
        local_t2p_l62_b3013a9588_21 = value_11
        value_23 = local_t2p_l62_b3013a9588_21
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = len(value_24.cells)
        value_26 = int(value_25) & ((1 << 64) - 1)
        value_27 = float(value_26)
        value_28 = value_27 == 0.0
        if value_28:
            value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        else:
            pass
        value_30 = local_t2p_l62_b3013a9588_21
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
        local_t2p_l63_db453540ac_34 = value_34
        value_36 = local_t2p_l63_db453540ac_34
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
        value_39 = not (value_38)
        if value_39:
            while True:
                value_40 = local_t2p_l63_db453540ac_34
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44._value if not value_44._state else value_44.get()
                value_46 = len(value_45.cells)
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = float(value_47)
                value_49 = value_48 != 0.0
                value_50 = value_49
                if not value_50:
                    break
                try:
                    value_51 = local_t2p_l63_db453540ac_34
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = 0.0
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_56.cells):
                        raise PortableFault(1, None)
                    value_59 = value_56.cells[value_58]
                    value_59 = value_59._value if not value_59._state else value_59.get()
                    local_t2p_l64_adcd6ff785_59 = value_59
                    value_61 = None
                    try:
                        value_63 = local_t2p_l63_db453540ac_34
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_62 = value_64
                    except PortableFault as value_65:
                        value_61 = value_65
                        value_62 = None
                    value_66 = local_t2p_l63_db453540ac_34
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                    value_69 = local_t2p_l64_adcd6ff785_59
                    value_70 = fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757(state, value_68, value_69, True)
                    if value_61 is not None:
                        raise value_61
                    value_62._cell(0).value = value_70
                    value_71 = None
                    try:
                        value_73 = local_t2p_l63_db453540ac_34
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_72 = value_74
                    except PortableFault as value_75:
                        value_71 = value_75
                        value_72 = None
                    value_76 = local_t2p_l63_db453540ac_34
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76._value if not value_76._state else value_76.get()
                    value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                    value_79 = local_t2p_l64_adcd6ff785_59
                    value_80 = fn_t2p_rt_browser_editable_ts_adjusted_6206_4609d05757(state, value_78, value_79, True)
                    if value_71 is not None:
                        raise value_71
                    value_72._cell(1).value = value_80
                    value_81 = None
                    try:
                        value_83 = local_t2p_l63_db453540ac_34
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_82 = value_84
                    except PortableFault as value_85:
                        value_81 = value_85
                        value_82 = None
                    value_86 = local_t2p_l64_adcd6ff785_59
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86._value if not value_86._state else value_86.get()
                    value_88 = (value_87._fields[6].get() if value_87._addressed & (1 << 6) else value_87._fields[6])
                    if value_81 is not None:
                        raise value_81
                    value_82._cell(3).value = value_88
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
        else:
            pass
        value_89 = local_t2p_l63_db453540ac_34
        return value_89
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649 = False
def fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649 = True
    try:
        value_3 = local_t2p_l65_f9c133897b_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
        value_6 = not (value_5)
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l66_5e235f308e_1
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
            value_11 = value_10 == "attributes"
            value_7 = value_11
        if value_7:
            return None
        else:
            pass
        value_12 = local_t2p_l66_5e235f308e_1
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
        value_15 = value_14 == "characterData"
        local_t2p_l67_c324e1f797_15 = value_15
        value_17 = _Vector([], 0)
        local_t2p_l68_7c1e8a52bd_17 = _Cell(value_17)
        value_19 = local_t2p_l68_7c1e8a52bd_17
        value_20 = value_19
        local_t2p_l69_b7c6e616fa_20 = value_20
        local_t2p_l70_df915044d4_21 = 0.0
        while True:
            value_23 = local_t2p_l70_df915044d4_21
            value_24 = local_t2p_l66_5e235f308e_1
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_23 < value_30
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = local_t2p_l69_b7c6e616fa_20
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = local_t2p_l66_5e235f308e_1
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l70_df915044d4_21
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                if value_41 < 0 or value_41 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_42 = value_38.cells[value_41]
                value_42 = value_42._value if not value_42._state else value_42.get()
                value_43 = value_34.capacity
                try:
                    value_34.cells.append(_Cell(value_42))
                    value_44 = len(value_34.cells)
                    value_34.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                    if value_34.capacity != value_43:
                        value_34.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l70_df915044d4_21
                value_46 = value_45 + 1.0
                local_t2p_l70_df915044d4_21 = value_46
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l71_410ee583b3_46 = 0.0
        while True:
            value_48 = local_t2p_l71_410ee583b3_46
            value_49 = local_t2p_l69_b7c6e616fa_20
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = len(value_50.cells)
            value_52 = int(value_51) & ((1 << 64) - 1)
            value_53 = float(value_52)
            value_54 = value_48 < value_53
            value_55 = value_54
            if not value_55:
                break
            try:
                value_56 = local_t2p_l65_f9c133897b_0
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                value_61 = local_t2p_l69_b7c6e616fa_20
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61._value if not value_61._state else value_61.get()
                value_63 = local_t2p_l71_410ee583b3_46
                value_64 = value_63
                if math.isnan(value_64):
                    value_64 = 0
                elif math.isinf(value_64):
                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                else:
                    value_64 = int(value_64)
                value_65 = int(value_64) & ((1 << 64) - 1)
                if value_65 < 0 or value_65 >= len(value_62.cells):
                    raise PortableFault(1, None)
                value_66 = value_62.cells[value_65]
                value_66 = value_66._value if not value_66._state else value_66.get()
                value_67 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_60, value_66, True)
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67._value if not value_67._state else value_67.get()
                value_69 = (value_68._fields[6].get() if value_68._addressed & (1 << 6) else value_68._fields[6])
                local_t2p_l72_8a8b358134_69 = value_69
                local_t2p_l73_0c46b7f83c_70 = 0.0
                while True:
                    value_72 = local_t2p_l73_0c46b7f83c_70
                    value_73 = local_t2p_l72_8a8b358134_69
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = len(value_74.cells)
                    value_76 = int(value_75) & ((1 << 64) - 1)
                    value_77 = float(value_76)
                    value_78 = value_72 < value_77
                    value_79 = value_78
                    if not value_79:
                        break
                    try:
                        value_80 = local_t2p_l69_b7c6e616fa_20
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80._value if not value_80._state else value_80.get()
                        value_82 = local_t2p_l72_8a8b358134_69
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82._value if not value_82._state else value_82.get()
                        value_84 = local_t2p_l73_0c46b7f83c_70
                        value_85 = value_84
                        if math.isnan(value_85):
                            value_85 = 0
                        elif math.isinf(value_85):
                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                        else:
                            value_85 = int(value_85)
                        value_86 = int(value_85) & ((1 << 64) - 1)
                        if value_86 < 0 or value_86 >= len(value_83.cells):
                            raise PortableFault(1, None)
                        value_87 = value_83.cells[value_86]
                        value_87 = value_87._value if not value_87._state else value_87.get()
                        value_88 = value_81.capacity
                        try:
                            value_81.cells.append(_Cell(value_87))
                            value_89 = len(value_81.cells)
                            value_81.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                            if value_81.capacity != value_88:
                                value_81.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_90 = local_t2p_l73_0c46b7f83c_70
                        value_91 = value_90 + 1.0
                        local_t2p_l73_0c46b7f83c_70 = value_91
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_92 = local_t2p_l71_410ee583b3_46
                value_93 = value_92 + 1.0
                local_t2p_l71_410ee583b3_46 = value_93
            except _Continue:
                continue
            except _Break:
                break
        value_94 = _Vector([], 0)
        local_t2p_l74_dfd2936577_94 = _Cell(value_94)
        value_96 = local_t2p_l74_dfd2936577_94
        value_97 = value_96
        value_98 = Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(value_97)
        local_t2p_l75_8904cfc5f1_98 = _Cell(value_98)
        value_100 = local_t2p_l75_8904cfc5f1_98
        value_101 = value_100
        local_t2p_l76_7abea40ec6_101 = value_101
        value_103 = local_t2p_l66_5e235f308e_1
        if value_103 is None:
            raise PortableFault(1, None)
        value_104 = value_103._value if not value_103._state else value_103.get()
        value_105 = (value_104._fields[6].get() if value_104._addressed & (1 << 6) else value_104._fields[6])
        value_106 = value_105 < 0.0
        if value_106:
            value_107 = 0.0
        else:
            value_108 = local_t2p_l65_f9c133897b_0
            if value_108 is None:
                raise PortableFault(1, None)
            value_109 = value_108._value if not value_108._state else value_108.get()
            value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
            value_111 = local_t2p_l66_5e235f308e_1
            if value_111 is None:
                raise PortableFault(1, None)
            value_112 = value_111._value if not value_111._state else value_111.get()
            value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
            value_114 = local_t2p_l66_5e235f308e_1
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_116 = (value_115._fields[6].get() if value_115._addressed & (1 << 6) else value_115._fields[6])
            value_117 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_110, value_113, value_116, True)
            value_118 = value_117 + 1.0
            value_107 = value_118
        local_t2p_l77_93acd82ba8_118 = value_107
        value_120 = local_t2p_l66_5e235f308e_1
        if value_120 is None:
            raise PortableFault(1, None)
        value_121 = value_120._value if not value_120._state else value_120.get()
        value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
        value_123 = local_t2p_l77_93acd82ba8_118
        value_124 = local_t2p_l69_b7c6e616fa_20
        value_125 = local_t2p_l66_5e235f308e_1
        if value_125 is None:
            raise PortableFault(1, None)
        value_126 = value_125._value if not value_125._state else value_125.get()
        value_127 = (value_126._fields[5].get() if value_126._addressed & (1 << 5) else value_126._fields[5])
        if value_127 is None:
            raise PortableFault(1, None)
        value_128 = value_127._value if not value_127._state else value_127.get()
        value_129 = len(value_128.cells)
        value_130 = int(value_129) & ((1 << 64) - 1)
        value_131 = float(value_130)
        value_132 = local_t2p_l66_5e235f308e_1
        if value_132 is None:
            raise PortableFault(1, None)
        value_133 = value_132._value if not value_132._state else value_132.get()
        value_134 = (value_133._fields[4].get() if value_133._addressed & (1 << 4) else value_133._fields[4])
        if value_134 is None:
            raise PortableFault(1, None)
        value_135 = value_134._value if not value_134._state else value_134.get()
        value_136 = len(value_135.cells)
        value_137 = int(value_136) & ((1 << 64) - 1)
        value_138 = float(value_137)
        value_139 = local_t2p_l67_c324e1f797_15
        value_140 = local_t2p_l76_7abea40ec6_101
        value_141 = Type_t2p_rt_browser_editable_ts_Edit_3836____f68bd52e96(value_122, value_123, value_124, value_131, value_138, value_139, value_140)
        local_t2p_l78_74f2c69a00_141 = _Cell(value_141)
        value_143 = local_t2p_l78_74f2c69a00_141
        value_144 = value_143
        local_t2p_l79_e582939d8a_144 = value_144
        value_146 = local_t2p_l65_f9c133897b_0
        if value_146 is None:
            raise PortableFault(1, None)
        value_147 = value_146._value if not value_146._state else value_146.get()
        value_148 = (value_147._fields[7].get() if value_147._addressed & (1 << 7) else value_147._fields[7])
        if value_148 is None:
            raise PortableFault(1, None)
        value_149 = value_148._value if not value_148._state else value_148.get()
        value_150 = (value_149._fields[0].get() if value_149._addressed & (1 << 0) else value_149._fields[0])
        if value_150 is None:
            raise PortableFault(1, None)
        value_151 = value_150._value if not value_150._state else value_150.get()
        value_152 = local_t2p_l79_e582939d8a_144
        value_153 = value_151.capacity
        try:
            value_151.cells.append(_Cell(value_152))
            value_154 = len(value_151.cells)
            value_151.capacity = value_153 if value_154 <= value_153 else max(value_154, max(1, value_153 * 2))
            if value_151.capacity != value_153:
                value_151.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_155 = None
        try:
            value_157 = local_t2p_l65_f9c133897b_0
            if value_157 is None:
                raise PortableFault(1, None)
            value_158 = value_157._value if not value_157._state else value_157.get()
            value_156 = value_158
        except PortableFault as value_159:
            value_155 = value_159
            value_156 = None
        value_160 = local_t2p_l76_7abea40ec6_101
        if value_155 is not None:
            raise value_155
        value_156._cell(7).value = value_160
        value_161 = local_t2p_l65_f9c133897b_0
        if value_161 is None:
            raise PortableFault(1, None)
        value_162 = value_161._value if not value_161._state else value_161.get()
        value_163 = (value_162._fields[4].get() if value_162._addressed & (1 << 4) else value_162._fields[4])
        value_164 = value_163.tag
        value_165 = value_164 == 7
        if value_165:
            value_166 = _Vector([], 0)
            local_t2p_l80_57d75c6e32_166 = _Cell(value_166)
            value_168 = local_t2p_l80_57d75c6e32_166
            value_169 = value_168
            local_t2p_l81_ac80d6242e_169 = value_169
            value_171 = local_t2p_l65_f9c133897b_0
            if value_171 is None:
                raise PortableFault(1, None)
            value_172 = value_171._value if not value_171._state else value_171.get()
            value_173 = (value_172._fields[3].get() if value_172._addressed & (1 << 3) else value_172._fields[3])
            value_174 = local_t2p_l65_f9c133897b_0
            if value_174 is None:
                raise PortableFault(1, None)
            value_175 = value_174._value if not value_174._state else value_174.get()
            value_176 = (value_175._fields[4].get() if value_175._addressed & (1 << 4) else value_175._fields[4])
            if value_176.tag != 7:
                raise PortableFault(1, None)
            value_177 = (value_176._payload[0] if type(value_176._payload) is tuple else value_176._payload[0].get())
            value_178 = local_t2p_l81_ac80d6242e_169
            if not isinstance(value_173, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_173.check(state._heap, value_177, 1, "t2p: invalid weak-table handle")
            value_179 = value_173.entries.get(id(value_177))
            if value_179 is None:
                value_180 = value_178
            else:
                value_180 = value_179[1]
            value_181 = value_180
            if value_181 is None:
                raise PortableFault(1, None)
            value_182 = value_181._value if not value_181._state else value_181.get()
            value_183 = 0.0
            if math.isnan(value_183):
                value_183 = 0
            elif math.isinf(value_183):
                value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
            else:
                value_183 = int(value_183)
            value_184 = int(value_183) & ((1 << 64) - 1)
            if value_184 < 0 or value_184 >= len(value_182.cells):
                raise PortableFault(1, None)
            value_185 = value_182.cells[value_184]
            value_185 = value_185._value if not value_185._state else value_185.get()
            local_t2p_l82_620cd159b2_185 = value_185
            value_187 = local_t2p_l82_620cd159b2_185
            if value_187 is None:
                raise PortableFault(1, None)
            value_188 = value_187._value if not value_187._state else value_187.get()
            value_189 = (value_188._fields[0].get() if value_188._addressed & (1 << 0) else value_188._fields[0])
            local_t2p_l83_8862fa430a_189 = value_189
            value_191 = local_t2p_l82_620cd159b2_185
            if value_191 is None:
                raise PortableFault(1, None)
            value_192 = value_191._value if not value_191._state else value_191.get()
            value_193 = (value_192._fields[1].get() if value_192._addressed & (1 << 1) else value_192._fields[1])
            local_t2p_l84_b80febd6a6_193 = value_193
            value_195 = local_t2p_l65_f9c133897b_0
            value_196 = local_t2p_l65_f9c133897b_0
            if value_196 is None:
                raise PortableFault(1, None)
            value_197 = value_196._value if not value_196._state else value_196.get()
            value_198 = (value_197._fields[4].get() if value_197._addressed & (1 << 4) else value_197._fields[4])
            value_199 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_195, value_198, True)
            value_200 = local_t2p_l83_8862fa430a_189
            value_201 = local_t2p_l82_620cd159b2_185
            if value_201 is None:
                raise PortableFault(1, None)
            value_202 = value_201._value if not value_201._state else value_201.get()
            value_203 = (value_202._fields[0].get() if value_202._addressed & (1 << 0) else value_202._fields[0])
            value_204 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_200, value_203, True)
            value_205 = not (value_204)
            value_206 = value_205
            if not value_205:
                value_207 = local_t2p_l84_b80febd6a6_193
                value_208 = local_t2p_l82_620cd159b2_185
                if value_208 is None:
                    raise PortableFault(1, None)
                value_209 = value_208._value if not value_208._state else value_208.get()
                value_210 = (value_209._fields[1].get() if value_209._addressed & (1 << 1) else value_209._fields[1])
                value_211 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_207, value_210, True)
                value_212 = not (value_211)
                value_206 = value_212
            if value_206:
                value_213 = None
                try:
                    value_215 = local_t2p_l65_f9c133897b_0
                    if value_215 is None:
                        raise PortableFault(1, None)
                    value_216 = value_215._value if not value_215._state else value_215.get()
                    value_214 = value_216
                except PortableFault as value_217:
                    value_213 = value_217
                    value_214 = None
                if value_213 is not None:
                    raise value_213
                value_214._cell(6).value = True
            else:
                pass
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e = False
def fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e"
    if not _by_value:
        local_t2p_l85_d19e62c43f_0 = local_t2p_l85_d19e62c43f_0._value if not local_t2p_l85_d19e62c43f_0._state else local_t2p_l85_d19e62c43f_0.get()
        local_t2p_l86_e42fdd540d_1 = local_t2p_l86_e42fdd540d_1._value if not local_t2p_l86_e42fdd540d_1._state else local_t2p_l86_e42fdd540d_1.get()
        local_t2p_l87_b8501ed3b0_2 = local_t2p_l87_b8501ed3b0_2._value if not local_t2p_l87_b8501ed3b0_2._state else local_t2p_l87_b8501ed3b0_2.get()
        local_t2p_l88_53a4f681e3_3 = local_t2p_l88_53a4f681e3_3._value if not local_t2p_l88_53a4f681e3_3._state else local_t2p_l88_53a4f681e3_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e = True
    try:
        value_5 = local_t2p_l88_53a4f681e3_3
        if value_5:
            value_7 = local_t2p_l85_d19e62c43f_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_6 = value_9
        else:
            value_10 = local_t2p_l85_d19e62c43f_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
            value_6 = value_12
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_13, True)
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_14, True)
        local_t2p_l89_8ab40717a2_15 = value_15
        value_17 = local_t2p_l89_8ab40717a2_15
        value_18 = value_17.tag
        value_19 = value_18 != 7
        if value_19:
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: range wrapper expected", True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l88_53a4f681e3_3
        if value_21:
            value_23 = _Vector([], 0)
            local_t2p_l90_7eadb0def4_23 = _Cell(value_23)
            value_25 = local_t2p_l90_7eadb0def4_23
            value_26 = value_25
            value_27 = Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(value_26)
            local_t2p_l91_73f9084c56_27 = _Cell(value_27)
            value_29 = local_t2p_l91_73f9084c56_27
            value_30 = value_29
            value_22 = value_30
        else:
            value_31 = local_t2p_l85_d19e62c43f_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[7].get() if value_32._addressed & (1 << 7) else value_32._fields[7])
            value_22 = value_33
        local_t2p_l92_887e886a3b_33 = value_22
        value_35 = local_t2p_l86_e42fdd540d_1
        value_36 = local_t2p_l87_b8501ed3b0_2
        value_37 = local_t2p_l88_53a4f681e3_3
        value_38 = local_t2p_l92_887e886a3b_33
        value_39 = Type_t2p_rt_browser_editable_ts_Span_3986____9992db6c9e(value_35, value_36, value_37, value_38)
        local_t2p_l93_bae8f70828_39 = _Cell(value_39)
        value_41 = local_t2p_l93_bae8f70828_39
        value_42 = value_41
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l94_457d2acd90_44 = _Cell(value_44)
        value_46 = local_t2p_l94_457d2acd90_44
        value_47 = value_46
        local_t2p_l95_83189293b8_47 = value_47
        value_49 = local_t2p_l88_53a4f681e3_3
        value_50 = not (value_49)
        if value_50:
            value_51 = None
            try:
                value_53 = local_t2p_l85_d19e62c43f_0
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_52 = value_54
            except PortableFault as value_55:
                value_51 = value_55
                value_52 = None
            if value_51 is not None:
                raise value_51
            value_52._cell(8).value = True
        else:
            pass
        value_56 = None
        try:
            value_58 = local_t2p_l89_8ab40717a2_15
            if value_58.tag != 7:
                raise PortableFault(1, None)
            value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_57 = value_60
        except PortableFault as value_61:
            value_56 = value_61
            value_57 = None
        if value_56 is not None:
            raise value_56
        value_57._cell(10).value = True
        value_62 = local_t2p_l85_d19e62c43f_0
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
        value_65 = local_t2p_l89_8ab40717a2_15
        if value_65.tag != 7:
            raise PortableFault(1, None)
        value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
        value_67 = local_t2p_l95_83189293b8_47
        if not isinstance(value_64, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_64.check(state._heap, value_66, 1, "t2p: invalid weak-table handle")
        value_64.set_entry(value_66, value_67)
        value_68 = local_t2p_l89_8ab40717a2_15
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600 = False
def fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600"
    if not _by_value:
        local_t2p_l96_15cb31a92e_0 = local_t2p_l96_15cb31a92e_0._value if not local_t2p_l96_15cb31a92e_0._state else local_t2p_l96_15cb31a92e_0.get()
        local_t2p_l97_710aa6b62f_1 = local_t2p_l97_710aa6b62f_1._value if not local_t2p_l97_710aa6b62f_1._state else local_t2p_l97_710aa6b62f_1.get()
        local_t2p_l98_fb80d8a83a_2 = local_t2p_l98_fb80d8a83a_2._value if not local_t2p_l98_fb80d8a83a_2._state else local_t2p_l98_fb80d8a83a_2.get()
        local_t2p_l99_92f082e013_3 = local_t2p_l99_92f082e013_3._value if not local_t2p_l99_92f082e013_3._state else local_t2p_l99_92f082e013_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600 = True
    try:
        value_5 = local_t2p_l96_15cb31a92e_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = local_t2p_l97_710aa6b62f_1
        value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_7, value_8, True)
        local_t2p_l100_b145b592de_9 = value_9
        value_11 = local_t2p_l100_b145b592de_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = value_13 == "#text"
        if value_14:
            value_15 = local_t2p_l100_b145b592de_9
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
            value_18 = len(value_17.encode('utf-16-le')) // 2
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            local_t2p_l101_11840e347f_20 = value_20
            value_22 = local_t2p_l97_710aa6b62f_1
            value_23 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_22, 0.0)
            local_t2p_l102_cfdbf1cea5_23 = _Cell(value_23)
            value_25 = local_t2p_l102_cfdbf1cea5_23
            value_26 = value_25
            local_t2p_l103_c6600a5705_26 = value_26
            value_28 = local_t2p_l97_710aa6b62f_1
            value_29 = local_t2p_l101_11840e347f_20
            value_30 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_28, value_29)
            local_t2p_l104_7e36effbcb_30 = _Cell(value_30)
            value_32 = local_t2p_l104_7e36effbcb_30
            value_33 = value_32
            local_t2p_l105_94afa48e74_33 = value_33
            value_35 = local_t2p_l96_15cb31a92e_0
            value_36 = local_t2p_l98_fb80d8a83a_2
            value_37 = local_t2p_l105_94afa48e74_33
            value_38 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_35, value_36, value_37, True)
            value_39 = not (value_38)
            value_40 = value_39
            if not value_39:
                value_41 = local_t2p_l96_15cb31a92e_0
                value_42 = local_t2p_l103_c6600a5705_26
                value_43 = local_t2p_l99_92f082e013_3
                value_44 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_41, value_42, value_43, True)
                value_45 = not (value_44)
                value_40 = value_45
            if value_40:
                return ""
            else:
                pass
            value_46 = local_t2p_l100_b145b592de_9
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[4].get() if value_47._addressed & (1 << 4) else value_47._fields[4])
            value_49 = value_48.encode('utf-16-le')
            def value_50(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_51 = value_50(value_49)
            local_t2p_l106_ce297db04e_51 = _Cell(value_51)
            value_53 = local_t2p_l106_ce297db04e_51
            value_54 = value_53
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = local_t2p_l98_fb80d8a83a_2
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
            value_59 = local_t2p_l97_710aa6b62f_1
            value_60 = value_58 == value_59
            if value_60:
                value_62 = local_t2p_l98_fb80d8a83a_2
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                value_61 = value_64
            else:
                value_61 = 0.0
            value_65 = value_61
            if math.isnan(value_65):
                value_65 = 0
            elif math.isinf(value_65):
                value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
            else:
                value_65 = int(value_65)
            value_66 = int(value_65) & ((1 << 64) - 1)
            value_67 = local_t2p_l99_92f082e013_3
            if value_67 is None:
                raise PortableFault(1, None)
            value_68 = value_67._value if not value_67._state else value_67.get()
            value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
            value_70 = local_t2p_l97_710aa6b62f_1
            value_71 = value_69 == value_70
            if value_71:
                value_73 = local_t2p_l99_92f082e013_3
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                value_72 = value_75
            else:
                value_76 = local_t2p_l101_11840e347f_20
                value_72 = value_76
            value_77 = value_72
            if math.isnan(value_77):
                value_77 = 0
            elif math.isinf(value_77):
                value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
            else:
                value_77 = int(value_77)
            value_78 = int(value_77) & ((1 << 64) - 1)
            if value_66 < 0 or value_78 < value_66 or value_78 > len(value_55.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_79 = bytearray()
            for value_80 in range(value_66, value_78):
                value_81 = value_55.cells[value_80]
                value_81 = value_81._value if not value_81._state else value_81.get()
                if not (0 <= value_81 <= 65535) or int(value_81) != value_81:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_82 = int(value_81)
                value_79.append(value_82 & 255)
                value_79.append(value_82 >> 8)
            try:
                value_83 = value_79.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            return value_83
        else:
            pass
        local_t2p_l107_4e12ac27c8_83 = ""
        local_t2p_l108_d9cd7b3475_84 = 0.0
        while True:
            value_86 = local_t2p_l108_d9cd7b3475_84
            value_87 = local_t2p_l100_b145b592de_9
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = (value_88._fields[6].get() if value_88._addressed & (1 << 6) else value_88._fields[6])
            if value_89 is None:
                raise PortableFault(1, None)
            value_90 = value_89._value if not value_89._state else value_89.get()
            value_91 = len(value_90.cells)
            value_92 = int(value_91) & ((1 << 64) - 1)
            value_93 = float(value_92)
            value_94 = value_86 < value_93
            value_95 = value_94
            if not value_95:
                break
            try:
                value_96 = local_t2p_l107_4e12ac27c8_83
                value_97 = local_t2p_l96_15cb31a92e_0
                value_98 = local_t2p_l100_b145b592de_9
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = (value_99._fields[6].get() if value_99._addressed & (1 << 6) else value_99._fields[6])
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = local_t2p_l108_d9cd7b3475_84
                value_103 = value_102
                if math.isnan(value_103):
                    value_103 = 0
                elif math.isinf(value_103):
                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                else:
                    value_103 = int(value_103)
                value_104 = int(value_103) & ((1 << 64) - 1)
                if value_104 < 0 or value_104 >= len(value_101.cells):
                    raise PortableFault(1, None)
                value_105 = value_101.cells[value_104]
                value_105 = value_105._value if not value_105._state else value_105.get()
                value_106 = local_t2p_l98_fb80d8a83a_2
                value_107 = local_t2p_l99_92f082e013_3
                value_108 = fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600(state, value_97, value_105, value_106, value_107, True)
                value_109 = value_96 + value_108
                local_t2p_l107_4e12ac27c8_83 = value_109
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_110 = local_t2p_l108_d9cd7b3475_84
                value_111 = value_110 + 1.0
                local_t2p_l108_d9cd7b3475_84 = value_111
            except _Continue:
                continue
            except _Break:
                break
        value_112 = local_t2p_l107_4e12ac27c8_83
        return value_112
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d = False
def fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d = True
    try:
        value_3 = local_t2p_l110_ea352cdc7a_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        value_6 = local_t2p_l110_ea352cdc7a_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_5, value_8, True)
        if value_9:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l109_9cb708f1bd_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        value_14 = local_t2p_l109_9cb708f1bd_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        value_17 = local_t2p_l110_ea352cdc7a_1
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = local_t2p_l110_ea352cdc7a_1
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
        value_23 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_16, value_19, value_22, True)
        value_24 = local_t2p_l110_ea352cdc7a_1
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        value_27 = local_t2p_l110_ea352cdc7a_1
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
        value_30 = fn_t2p_rt_browser_editable_ts_textBetween_8_e2d0b4a600(state, value_13, value_23, value_26, value_29, True)
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_30, True)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e = False
def fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
        local_t2p_l113_2af19f2002_2 = local_t2p_l113_2af19f2002_2._value if not local_t2p_l113_2af19f2002_2._state else local_t2p_l113_2af19f2002_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e, unit_978244ecfe9e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e = True
    try:
        value_4 = local_t2p_l111_90fcc95819_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l112_d2555c70f0_1
        value_8 = "get " + value_7
        value_9 = local_t2p_l112_d2555c70f0_1
        value_10 = "function get " + value_9
        value_11 = value_10 + "() { [native code] }"
        value_12 = local_t2p_l113_2af19f2002_2
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = value_15.clone() if value_15 is not None else None
                value_17 = _Cell(value_16)
                return value_14(value_17)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76), (state, capture0,))
        value_18 = value_14(value_13)
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_8, 0.0, value_11, False, True, value_18, True)
        local_t2p_l114_c1b047f1d0_19 = value_19
        value_21 = local_t2p_l111_90fcc95819_0
        if value_21.tag != 7:
            raise PortableFault(1, None)
        value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
        value_23 = local_t2p_l112_d2555c70f0_1
        value_24 = local_t2p_l114_c1b047f1d0_19
        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_22, value_23, value_24, value_25, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9 = False
def fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, local_t2p_l117_eddef7ff3e_2, local_t2p_l118_0f6ac37989_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
        local_t2p_l117_eddef7ff3e_2 = local_t2p_l117_eddef7ff3e_2._value if not local_t2p_l117_eddef7ff3e_2._state else local_t2p_l117_eddef7ff3e_2.get()
        local_t2p_l118_0f6ac37989_3 = local_t2p_l118_0f6ac37989_3._value if not local_t2p_l118_0f6ac37989_3._state else local_t2p_l118_0f6ac37989_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9 = True
    try:
        value_5 = local_t2p_l115_7d3eede67d_0
        value_6 = value_5.tag
        value_7 = value_6 != 7
        if value_7:
            return None
        else:
            pass
        value_8 = local_t2p_l116_1b5eaeac14_1
        value_9 = local_t2p_l117_eddef7ff3e_2
        value_10 = local_t2p_l116_1b5eaeac14_1
        value_11 = "function " + value_10
        value_12 = value_11 + "() { [native code] }"
        value_13 = local_t2p_l118_0f6ac37989_3
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = value_16.clone() if value_16 is not None else None
                value_18 = _Cell(value_17)
                return value_15(value_18)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de), (state, capture0,))
        value_19 = value_15(value_14)
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_8, value_9, value_12, False, True, value_19, True)
        local_t2p_l119_ee62bc8e3f_20 = value_20
        value_22 = local_t2p_l115_7d3eede67d_0
        if value_22.tag != 7:
            raise PortableFault(1, None)
        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
        value_24 = local_t2p_l116_1b5eaeac14_1
        value_25 = local_t2p_l119_ee62bc8e3f_20
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_23, value_24, value_25, True, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7 = False
def fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
        local_t2p_l121_e79894b9e9_1 = local_t2p_l121_e79894b9e9_1._value if not local_t2p_l121_e79894b9e9_1._state else local_t2p_l121_e79894b9e9_1.get()
        local_t2p_l122_6062ad4e09_2 = local_t2p_l122_6062ad4e09_2._value if not local_t2p_l122_6062ad4e09_2._state else local_t2p_l122_6062ad4e09_2.get()
        local_t2p_l123_b768544202_3 = local_t2p_l123_b768544202_3._value if not local_t2p_l123_b768544202_3._state else local_t2p_l123_b768544202_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7 = True
    try:
        value_5 = local_t2p_l120_83e9545801_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
        local_t2p_l124_90f030d837_7 = value_7
        value_9 = local_t2p_l122_6062ad4e09_2
        value_10 = value_9.tag
        value_11 = value_10 != 7
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l123_b768544202_3
            value_14 = value_13.tag
            value_15 = value_14 != 7
            value_12 = value_15
        value_16 = value_12
        if not value_12:
            value_17 = local_t2p_l124_90f030d837_7
            value_18 = value_17.tag
            value_19 = value_18 != 7
            value_16 = value_19
        if value_16:
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing selection interface", True)
            return None
        else:
            pass
        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        local_t2p_l125_dfc203f750_21 = value_21
        value_23 = local_t2p_l122_6062ad4e09_2
        value_24 = local_t2p_l125_dfc203f750_21
        value_25 = _Cell(value_24)
        value_26 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l126_a538c967b7_28 = _Cell(value_28)
        value_30 = local_t2p_l126_a538c967b7_28
        value_31 = value_30
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_23, value_31, True)
        value_33 = local_t2p_l123_b768544202_3
        if value_33.tag != 7:
            raise PortableFault(1, None)
        value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
        value_35 = local_t2p_l122_6062ad4e09_2
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_34, "prototype", value_35, False, False, False, True)
        value_37 = local_t2p_l122_6062ad4e09_2
        if value_37.tag != 7:
            raise PortableFault(1, None)
        value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
        value_39 = local_t2p_l123_b768544202_3
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_38, "constructor", value_39, False, True, True, True)
        value_41 = local_t2p_l122_6062ad4e09_2
        if value_41.tag != 7:
            raise PortableFault(1, None)
        value_42 = (value_41._payload[0] if type(value_41._payload) is tuple else value_41._payload[0].get())
        value_43 = local_t2p_l125_dfc203f750_21
        value_44 = local_t2p_l121_e79894b9e9_1
        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_44, True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_42, value_43, value_45, False, False, True, True)
        local_t2p_l127_ca7e0756c7_46 = 0.0
        while True:
            value_48 = local_t2p_l127_ca7e0756c7_46
            value_49 = local_t2p_l124_90f030d837_7
            if value_49.tag != 7:
                raise PortableFault(1, None)
            value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
            if value_52 is None:
                raise PortableFault(1, None)
            value_53 = value_52._value if not value_52._state else value_52.get()
            value_54 = len(value_53.cells)
            value_55 = int(value_54) & ((1 << 64) - 1)
            value_56 = float(value_55)
            value_57 = value_48 < value_56
            value_58 = value_57
            if not value_58:
                break
            try:
                value_59 = local_t2p_l124_90f030d837_7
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
                value_64 = local_t2p_l127_ca7e0756c7_46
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
                local_t2p_l128_3a025aedb1_67 = value_67
                value_69 = local_t2p_l128_3a025aedb1_67
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                value_72 = value_71.tag
                value_73 = value_72 == 4
                value_74 = value_73
                if value_73:
                    value_75 = local_t2p_l128_3a025aedb1_67
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                    if value_77.tag != 4:
                        raise PortableFault(1, None)
                    value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
                    value_79 = local_t2p_l121_e79894b9e9_1
                    value_80 = value_78 == value_79
                    value_74 = value_80
                if value_74:
                    value_81 = None
                    try:
                        value_83 = local_t2p_l128_3a025aedb1_67
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_82 = value_84
                    except PortableFault as value_85:
                        value_81 = value_85
                        value_82 = None
                    value_86 = local_t2p_l123_b768544202_3
                    if value_81 is not None:
                        raise value_81
                    value_82._cell(1).value = value_86
                    value_87 = None
                    try:
                        value_89 = local_t2p_l128_3a025aedb1_67
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_88 = value_90
                    except PortableFault as value_91:
                        value_87 = value_91
                        value_88 = None
                    if value_87 is not None:
                        raise value_87
                    value_88._cell(8).value = ""
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_92 = local_t2p_l127_ca7e0756c7_46
                value_93 = value_92 + 1.0
                local_t2p_l127_ca7e0756c7_46 = value_93
            except _Continue:
                continue
            except _Break:
                break
        value_94 = local_t2p_l121_e79894b9e9_1
        value_95 = "t2p: missing window interface " + value_94
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_95, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a = False
def fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a"
    if not _by_value:
        local_t2p_l129_56603719a4_0 = local_t2p_l129_56603719a4_0._value if not local_t2p_l129_56603719a4_0._state else local_t2p_l129_56603719a4_0.get()
        local_t2p_l130_57da4bd172_1 = local_t2p_l130_57da4bd172_1._value if not local_t2p_l130_57da4bd172_1._state else local_t2p_l130_57da4bd172_1.get()
        local_t2p_l131_8161343142_2 = local_t2p_l131_8161343142_2._value if not local_t2p_l131_8161343142_2._state else local_t2p_l131_8161343142_2.get()
        local_t2p_l132_5f21fb8a24_3 = local_t2p_l132_5f21fb8a24_3._value if not local_t2p_l132_5f21fb8a24_3._state else local_t2p_l132_5f21fb8a24_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a = True
    try:
        value_5 = local_t2p_l129_56603719a4_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l133_93c8fd8dd5_7 = value_7
        value_9 = local_t2p_l129_56603719a4_0
        value_10 = local_t2p_l130_57da4bd172_1
        value_11 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_9, value_10, True)
        local_t2p_l134_a802cd0be7_11 = value_11
        value_13 = local_t2p_l131_8161343142_2
        value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "Range", value_13, True)
        local_t2p_l135_096085a258_14 = value_14
        value_16 = local_t2p_l134_a802cd0be7_11
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
        if value_18:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            raise _Return(value_19)
        else:
            pass
        value_20 = local_t2p_l134_a802cd0be7_11
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        local_t2p_l136_ae846fa7aa_22 = value_22
        value_24 = local_t2p_l134_a802cd0be7_11
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
        local_t2p_l137_81d478ef98_26 = value_26
        value_28 = local_t2p_l131_8161343142_2
        value_29 = value_28 == "toString"
        if value_29:
            value_30 = local_t2p_l129_56603719a4_0
            value_31 = local_t2p_l134_a802cd0be7_11
            value_32 = fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d(state, value_30, value_31, True)
            raise _Return(value_32)
        else:
            pass
        value_33 = local_t2p_l131_8161343142_2
        value_34 = value_33 == "cloneRange"
        if value_34:
            value_35 = local_t2p_l129_56603719a4_0
            value_36 = local_t2p_l136_ae846fa7aa_22
            value_37 = local_t2p_l137_81d478ef98_26
            value_38 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_35, value_36, value_37, False, True)
            raise _Return(value_38)
        else:
            pass
        value_39 = local_t2p_l131_8161343142_2
        value_40 = value_39 == "collapse"
        if value_40:
            value_41 = local_t2p_l132_5f21fb8a24_3
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = len(value_42.cells)
            value_44 = int(value_43) & ((1 << 64) - 1)
            value_45 = float(value_44)
            value_46 = value_45 > 0.0
            value_47 = value_46
            if value_46:
                value_48 = local_t2p_l132_5f21fb8a24_3
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = 0.0
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_52 = value_49.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
                value_47 = value_53
            if value_47:
                value_55 = local_t2p_l136_ae846fa7aa_22
                value_54 = value_55
            else:
                value_56 = local_t2p_l137_81d478ef98_26
                value_54 = value_56
            local_t2p_l138_ca7e7b6362_56 = value_54
            value_58 = None
            try:
                value_60 = local_t2p_l134_a802cd0be7_11
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_59 = value_61
            except PortableFault as value_62:
                value_58 = value_62
                value_59 = None
            value_63 = local_t2p_l138_ca7e7b6362_56
            if value_58 is not None:
                raise value_58
            value_59._cell(0).value = value_63
            value_64 = None
            try:
                value_66 = local_t2p_l134_a802cd0be7_11
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_65 = value_67
            except PortableFault as value_68:
                value_64 = value_68
                value_65 = None
            value_69 = local_t2p_l138_ca7e7b6362_56
            if value_64 is not None:
                raise value_64
            value_65._cell(1).value = value_69
        else:
            value_70 = local_t2p_l131_8161343142_2
            value_71 = value_70 == "setStart"
            value_72 = value_71
            if not value_71:
                value_73 = local_t2p_l131_8161343142_2
                value_74 = value_73 == "setEnd"
                value_72 = value_74
            local_t2p_l139_5521bc3a57_74 = value_72
            value_76 = local_t2p_l132_5f21fb8a24_3
            value_77 = local_t2p_l139_5521bc3a57_74
            if value_77:
                value_78 = 2.0
            else:
                value_78 = 1.0
            value_79 = local_t2p_l135_096085a258_14
            value_80 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_76, value_78, value_79, True)
            value_81 = local_t2p_l133_93c8fd8dd5_7
            value_82 = local_t2p_l132_5f21fb8a24_3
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
            value_87 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_81, value_86, "Node", True)
            local_t2p_l140_e536a2cffc_87 = value_87
            value_89 = local_t2p_l139_5521bc3a57_74
            if value_89:
                value_90 = local_t2p_l133_93c8fd8dd5_7
                value_91 = local_t2p_l140_e536a2cffc_87
                value_92 = local_t2p_l132_5f21fb8a24_3
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = 1.0
                if math.isnan(value_94):
                    value_94 = 0
                elif math.isinf(value_94):
                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                else:
                    value_94 = int(value_94)
                value_95 = int(value_94) & ((1 << 64) - 1)
                if value_95 < 0 or value_95 >= len(value_93.cells):
                    raise PortableFault(1, None)
                value_96 = value_93.cells[value_95]
                value_96 = value_96._value if not value_96._state else value_96.get()
                value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_96, True)
                value_98 = local_t2p_l135_096085a258_14
                value_99 = fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, value_90, value_91, value_97, value_98, True)
                local_t2p_l141_870182163f_99 = value_99
                value_101 = local_t2p_l131_8161343142_2
                value_102 = value_101 == "setStart"
                if value_102:
                    def value_103():
                        nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87
                        value_104 = local_t2p_l133_93c8fd8dd5_7
                        value_105 = local_t2p_l141_870182163f_99
                        value_106 = local_t2p_l137_81d478ef98_26
                        value_107 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_104, value_105, value_106, True)
                        value_108 = value_107 < 0.0
                        value_109 = value_108
                        if not value_108:
                            value_110 = local_t2p_l133_93c8fd8dd5_7
                            value_111 = local_t2p_l137_81d478ef98_26
                            value_112 = local_t2p_l141_870182163f_99
                            value_113 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_110, value_111, value_112, True)
                            value_109 = value_113
                        if value_109:
                            value_114 = None
                            try:
                                value_116 = local_t2p_l134_a802cd0be7_11
                                if value_116 is None:
                                    raise PortableFault(1, None)
                                value_117 = value_116._value if not value_116._state else value_116.get()
                                value_115 = value_117
                            except PortableFault as value_118:
                                value_114 = value_118
                                value_115 = None
                            value_119 = local_t2p_l141_870182163f_99
                            if value_114 is not None:
                                raise value_114
                            value_115._cell(1).value = value_119
                        else:
                            pass
                        value_120 = None
                        try:
                            value_122 = local_t2p_l134_a802cd0be7_11
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122._value if not value_122._state else value_122.get()
                            value_121 = value_123
                        except PortableFault as value_124:
                            value_120 = value_124
                            value_121 = None
                        value_125 = local_t2p_l141_870182163f_99
                        if value_120 is not None:
                            raise value_120
                        value_121._cell(0).value = value_125
                    value_103()
                else:
                    def value_126():
                        nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87
                        value_127 = local_t2p_l133_93c8fd8dd5_7
                        value_128 = local_t2p_l136_ae846fa7aa_22
                        value_129 = local_t2p_l141_870182163f_99
                        value_130 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_127, value_128, value_129, True)
                        value_131 = value_130 < 0.0
                        value_132 = value_131
                        if not value_131:
                            value_133 = local_t2p_l133_93c8fd8dd5_7
                            value_134 = local_t2p_l141_870182163f_99
                            value_135 = local_t2p_l136_ae846fa7aa_22
                            value_136 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_133, value_134, value_135, True)
                            value_132 = value_136
                        if value_132:
                            value_137 = None
                            try:
                                value_139 = local_t2p_l134_a802cd0be7_11
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139._value if not value_139._state else value_139.get()
                                value_138 = value_140
                            except PortableFault as value_141:
                                value_137 = value_141
                                value_138 = None
                            value_142 = local_t2p_l141_870182163f_99
                            if value_137 is not None:
                                raise value_137
                            value_138._cell(0).value = value_142
                        else:
                            pass
                        value_143 = None
                        try:
                            value_145 = local_t2p_l134_a802cd0be7_11
                            if value_145 is None:
                                raise PortableFault(1, None)
                            value_146 = value_145._value if not value_145._state else value_145.get()
                            value_144 = value_146
                        except PortableFault as value_147:
                            value_143 = value_147
                            value_144 = None
                        value_148 = local_t2p_l141_870182163f_99
                        if value_143 is not None:
                            raise value_143
                        value_144._cell(1).value = value_148
                    value_126()
            else:
                value_149 = local_t2p_l131_8161343142_2
                value_150 = value_149 == "selectNodeContents"
                if value_150:
                    value_151 = None
                    try:
                        value_153 = local_t2p_l134_a802cd0be7_11
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153._value if not value_153._state else value_153.get()
                        value_152 = value_154
                    except PortableFault as value_155:
                        value_151 = value_155
                        value_152 = None
                    def value_156():
                        nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87
                        value_157 = local_t2p_l140_e536a2cffc_87
                        value_158 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_157, 0.0)
                        local_t2p_l142_7614050236_158 = _Cell(value_158)
                        value_160 = local_t2p_l142_7614050236_158
                        value_161 = value_160
                        return value_161
                    value_162 = value_156()
                    if value_151 is not None:
                        raise value_151
                    value_152._cell(0).value = value_162
                    value_163 = None
                    try:
                        value_165 = local_t2p_l134_a802cd0be7_11
                        if value_165 is None:
                            raise PortableFault(1, None)
                        value_166 = value_165._value if not value_165._state else value_165.get()
                        value_164 = value_166
                    except PortableFault as value_167:
                        value_163 = value_167
                        value_164 = None
                    def value_168():
                        nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87
                        value_169 = local_t2p_l140_e536a2cffc_87
                        value_170 = local_t2p_l133_93c8fd8dd5_7
                        value_171 = local_t2p_l140_e536a2cffc_87
                        value_172 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_170, value_171, True)
                        value_173 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_169, value_172)
                        local_t2p_l143_6d81c35155_173 = _Cell(value_173)
                        value_175 = local_t2p_l143_6d81c35155_173
                        value_176 = value_175
                        return value_176
                    value_177 = value_168()
                    if value_163 is not None:
                        raise value_163
                    value_164._cell(1).value = value_177
                else:
                    value_178 = local_t2p_l133_93c8fd8dd5_7
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178._value if not value_178._state else value_178.get()
                    value_180 = (value_179._fields[0].get() if value_179._addressed & (1 << 0) else value_179._fields[0])
                    value_181 = local_t2p_l140_e536a2cffc_87
                    value_182 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_180, value_181, True)
                    if value_182 is None:
                        raise PortableFault(1, None)
                    value_183 = value_182._value if not value_182._state else value_182.get()
                    value_184 = (value_183._fields[5].get() if value_183._addressed & (1 << 5) else value_183._fields[5])
                    local_t2p_l144_afba9a0f90_184 = value_184
                    value_186 = local_t2p_l144_afba9a0f90_184
                    value_187 = value_186 < 0.0
                    if value_187:
                        def value_188():
                            nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87, local_t2p_l144_afba9a0f90_184
                            value_189 = local_t2p_l133_93c8fd8dd5_7
                            value_190 = local_t2p_l135_096085a258_14
                            value_191 = value_190 + "The given Node has no parent."
                            value_192 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_189, "InvalidStateError", value_191, True)
                            raise _Thrown("_exception_e18b50ad06c684", value_192, True)
                        value_188()
                    else:
                        pass
                    value_193 = local_t2p_l133_93c8fd8dd5_7
                    value_194 = local_t2p_l144_afba9a0f90_184
                    value_195 = local_t2p_l140_e536a2cffc_87
                    value_196 = fn_t2p_rt_browser_editable_ts_childIndex_51_8a86e943c7(state, value_193, value_194, value_195, True)
                    local_t2p_l145_0cd52f4c23_196 = value_196
                    value_198 = None
                    try:
                        value_200 = local_t2p_l134_a802cd0be7_11
                        if value_200 is None:
                            raise PortableFault(1, None)
                        value_201 = value_200._value if not value_200._state else value_200.get()
                        value_199 = value_201
                    except PortableFault as value_202:
                        value_198 = value_202
                        value_199 = None
                    def value_203():
                        nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87, local_t2p_l144_afba9a0f90_184, local_t2p_l145_0cd52f4c23_196
                        value_204 = local_t2p_l144_afba9a0f90_184
                        value_205 = local_t2p_l145_0cd52f4c23_196
                        value_206 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_204, value_205)
                        local_t2p_l146_e0c98ecf34_206 = _Cell(value_206)
                        value_208 = local_t2p_l146_e0c98ecf34_206
                        value_209 = value_208
                        return value_209
                    value_210 = value_203()
                    if value_198 is not None:
                        raise value_198
                    value_199._cell(0).value = value_210
                    value_211 = None
                    try:
                        value_213 = local_t2p_l134_a802cd0be7_11
                        if value_213 is None:
                            raise PortableFault(1, None)
                        value_214 = value_213._value if not value_213._state else value_213.get()
                        value_212 = value_214
                    except PortableFault as value_215:
                        value_211 = value_215
                        value_212 = None
                    def value_216():
                        nonlocal local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l135_096085a258_14, local_t2p_l139_5521bc3a57_74, local_t2p_l140_e536a2cffc_87, local_t2p_l144_afba9a0f90_184, local_t2p_l145_0cd52f4c23_196
                        value_217 = local_t2p_l144_afba9a0f90_184
                        value_218 = local_t2p_l145_0cd52f4c23_196
                        value_219 = value_218 + 1.0
                        value_220 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_217, value_219)
                        local_t2p_l147_f90dc91665_220 = _Cell(value_220)
                        value_222 = local_t2p_l147_f90dc91665_220
                        value_223 = value_222
                        return value_223
                    value_224 = value_216()
                    if value_211 is not None:
                        raise value_211
                    value_212._cell(1).value = value_224
        value_225 = local_t2p_l130_57da4bd172_1
        value_226 = local_t2p_l129_56603719a4_0
        if value_226 is None:
            raise PortableFault(1, None)
        value_227 = value_226._value if not value_226._state else value_226.get()
        value_228 = (value_227._fields[4].get() if value_227._addressed & (1 << 4) else value_227._fields[4])
        value_229 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_225, value_228, True)
        if value_229:
            value_230 = None
            try:
                value_232 = local_t2p_l129_56603719a4_0
                if value_232 is None:
                    raise PortableFault(1, None)
                value_233 = value_232._value if not value_232._state else value_232.get()
                value_231 = value_233
            except PortableFault as value_234:
                value_230 = value_234
                value_231 = None
            if value_230 is not None:
                raise value_230
            value_231._cell(6).value = True
        else:
            pass
        value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_235)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d = False
def fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d, unit_1b146fe98089, unit_557cc4ea44b0, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d = True
    try:
        value_3 = local_t2p_l148_6d4368a803_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
        local_t2p_l150_e87f8ce08f_5 = value_5
        value_7 = _Cell("AbstractRange")
        value_8 = _Cell("Range")
        value_9 = _Cell("StaticRange")
        value_10 = _Vector([value_7, value_8, value_9], 3)
        local_t2p_l151_9fc4f6207a_10 = _Cell(value_10)
        value_12 = local_t2p_l151_9fc4f6207a_10
        value_13 = value_12
        local_t2p_l152_3241db987f_13 = value_13
        local_t2p_l153_32630c5be0_14 = 0.0
        while True:
            value_16 = local_t2p_l153_32630c5be0_14
            value_17 = local_t2p_l152_3241db987f_13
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
                value_24 = local_t2p_l152_3241db987f_13
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l153_32630c5be0_14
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
                local_t2p_l154_d6377fcd0c_29 = value_29
                value_31 = local_t2p_l154_d6377fcd0c_29
                value_32 = local_t2p_l153_32630c5be0_14
                value_33 = value_32 == 2.0
                if value_33:
                    value_34 = 1.0
                else:
                    value_34 = 0.0
                def value_35():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_35()
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e), (state, ))
                value_36 = value_35()
                value_37 = local_t2p_l148_6d4368a803_0
                value_38 = _Cell(value_37)
                value_39 = local_t2p_l150_e87f8ce08f_5
                value_40 = _Cell(value_39)
                value_41 = local_t2p_l154_d6377fcd0c_29
                value_42 = _Cell(value_41)
                def value_43(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_44 = capture0._value if not capture0._state else capture0.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture1._value if not capture1._state else capture1.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture2._value if not capture2._state else capture2.get()
                        value_49 = _Cell(value_48)
                        return value_43(value_45, value_47, value_49)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37), (state, capture0, capture1, capture2,))
                value_50 = value_43(value_38, value_40, value_42)
                value_51 = local_t2p_l154_d6377fcd0c_29
                value_52 = "function " + value_51
                value_53 = value_52 + "() { [native code] }"
                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, value_31, value_34, value_36, value_50, value_53, True)
                local_t2p_l155_a896252f35_54 = value_54
                value_56 = local_t2p_l150_e87f8ce08f_5
                value_57 = local_t2p_l154_d6377fcd0c_29
                value_58 = local_t2p_l153_32630c5be0_14
                value_59 = value_58 == 0.0
                if value_59:
                    value_61 = local_t2p_l149_a3697c3e83_1
                    value_60 = value_61
                else:
                    value_62 = local_t2p_l153_32630c5be0_14
                    value_63 = value_62 == 1.0
                    if value_63:
                        value_65 = local_t2p_l148_6d4368a803_0
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65._value if not value_65._state else value_65.get()
                        value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                        value_64 = value_67
                    else:
                        value_68 = local_t2p_l148_6d4368a803_0
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                        value_64 = value_70
                    value_60 = value_64
                value_71 = local_t2p_l155_a896252f35_54
                value_72 = fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7(state, value_56, value_57, value_60, value_71, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_73 = local_t2p_l153_32630c5be0_14
                value_74 = value_73 + 1.0
                local_t2p_l153_32630c5be0_14 = value_74
            except _Continue:
                continue
            except _Break:
                break
        value_75 = [_Cell(item) for item in ("startContainer", "startOffset", "endContainer", "endOffset", "collapsed",)]
        value_76 = _Vector(value_75, 5)
        local_t2p_l156_cfe87aebb9_76 = _Cell(value_76)
        value_78 = local_t2p_l156_cfe87aebb9_76
        value_79 = value_78
        local_t2p_l157_50fb04dc1b_79 = value_79
        local_t2p_l158_d72a5b5a82_80 = 0.0
        while True:
            value_82 = local_t2p_l158_d72a5b5a82_80
            value_83 = local_t2p_l157_50fb04dc1b_79
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = len(value_84.cells)
            value_86 = int(value_85) & ((1 << 64) - 1)
            value_87 = float(value_86)
            value_88 = value_82 < value_87
            value_89 = value_88
            if not value_89:
                break
            try:
                value_90 = local_t2p_l157_50fb04dc1b_79
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = local_t2p_l158_d72a5b5a82_80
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
                local_t2p_l159_6525af1b89_95 = value_95
                value_97 = local_t2p_l149_a3697c3e83_1
                value_98 = local_t2p_l159_6525af1b89_95
                value_99 = local_t2p_l148_6d4368a803_0
                value_100 = _Cell(value_99)
                value_101 = local_t2p_l150_e87f8ce08f_5
                value_102 = _Cell(value_101)
                value_103 = local_t2p_l159_6525af1b89_95
                value_104 = _Cell(value_103)
                def value_105(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_106 = capture0._value if not capture0._state else capture0.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture1._value if not capture1._state else capture1.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture2._value if not capture2._state else capture2.get()
                        value_111 = _Cell(value_110)
                        return value_105(value_107, value_109, value_111)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5), (state, capture0, capture1, capture2,))
                value_112 = value_105(value_100, value_102, value_104)
                value_113 = fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, value_97, value_98, value_112, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_114 = local_t2p_l158_d72a5b5a82_80
                value_115 = value_114 + 1.0
                local_t2p_l158_d72a5b5a82_80 = value_115
            except _Continue:
                continue
            except _Break:
                break
        value_116 = local_t2p_l148_6d4368a803_0
        if value_116 is None:
            raise PortableFault(1, None)
        value_117 = value_116._value if not value_116._state else value_116.get()
        value_118 = (value_117._fields[1].get() if value_117._addressed & (1 << 1) else value_117._fields[1])
        value_119 = local_t2p_l148_6d4368a803_0
        value_120 = _Cell(value_119)
        value_121 = local_t2p_l150_e87f8ce08f_5
        value_122 = _Cell(value_121)
        def value_123(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_124 = capture0._value if not capture0._state else capture0.get()
                value_125 = _Cell(value_124)
                value_126 = capture1._value if not capture1._state else capture1.get()
                value_127 = _Cell(value_126)
                return value_123(value_125, value_127)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900), (state, capture0, capture1,))
        value_128 = value_123(value_120, value_122)
        value_129 = fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, value_118, "commonAncestorContainer", value_128, True)
        value_130 = [_Cell(item) for item in ("setStart", "setEnd", "selectNode", "selectNodeContents", "collapse", "cloneRange", "toString",)]
        value_131 = _Vector(value_130, 7)
        local_t2p_l160_dba3228c45_131 = _Cell(value_131)
        value_133 = local_t2p_l160_dba3228c45_131
        value_134 = value_133
        local_t2p_l161_56399994a4_134 = value_134
        local_t2p_l162_8080691cd2_135 = 0.0
        while True:
            value_137 = local_t2p_l162_8080691cd2_135
            value_138 = local_t2p_l161_56399994a4_134
            if value_138 is None:
                raise PortableFault(1, None)
            value_139 = value_138._value if not value_138._state else value_138.get()
            value_140 = len(value_139.cells)
            value_141 = int(value_140) & ((1 << 64) - 1)
            value_142 = float(value_141)
            value_143 = value_137 < value_142
            value_144 = value_143
            if not value_144:
                break
            try:
                value_145 = local_t2p_l161_56399994a4_134
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145._value if not value_145._state else value_145.get()
                value_147 = local_t2p_l162_8080691cd2_135
                value_148 = value_147
                if math.isnan(value_148):
                    value_148 = 0
                elif math.isinf(value_148):
                    value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                else:
                    value_148 = int(value_148)
                value_149 = int(value_148) & ((1 << 64) - 1)
                if value_149 < 0 or value_149 >= len(value_146.cells):
                    raise PortableFault(1, None)
                value_150 = value_146.cells[value_149]
                value_150 = value_150._value if not value_150._state else value_150.get()
                local_t2p_l163_2b47db7f96_150 = value_150
                value_152 = local_t2p_l148_6d4368a803_0
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152._value if not value_152._state else value_152.get()
                value_154 = (value_153._fields[1].get() if value_153._addressed & (1 << 1) else value_153._fields[1])
                value_155 = local_t2p_l163_2b47db7f96_150
                value_156 = local_t2p_l162_8080691cd2_135
                value_157 = value_156 < 2.0
                if value_157:
                    value_158 = 2.0
                else:
                    value_159 = local_t2p_l162_8080691cd2_135
                    value_160 = value_159 < 4.0
                    if value_160:
                        value_161 = 1.0
                    else:
                        value_161 = 0.0
                    value_158 = value_161
                value_162 = local_t2p_l148_6d4368a803_0
                value_163 = _Cell(value_162)
                value_164 = local_t2p_l163_2b47db7f96_150
                value_165 = _Cell(value_164)
                def value_166(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_167 = capture0._value if not capture0._state else capture0.get()
                        value_168 = _Cell(value_167)
                        value_169 = capture1._value if not capture1._state else capture1.get()
                        value_170 = _Cell(value_169)
                        return value_166(value_168, value_170)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a), (state, capture0, capture1,))
                value_171 = value_166(value_163, value_165)
                value_172 = fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, value_154, value_155, value_158, value_171, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_173 = local_t2p_l162_8080691cd2_135
                value_174 = value_173 + 1.0
                local_t2p_l162_8080691cd2_135 = value_174
            except _Continue:
                continue
            except _Break:
                break
        value_175 = local_t2p_l150_e87f8ce08f_5
        value_176 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_175, "Document", True, True)
        value_177 = local_t2p_l148_6d4368a803_0
        value_178 = _Cell(value_177)
        value_179 = local_t2p_l150_e87f8ce08f_5
        value_180 = _Cell(value_179)
        def value_181(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_182 = capture0._value if not capture0._state else capture0.get()
                value_183 = _Cell(value_182)
                value_184 = capture1._value if not capture1._state else capture1.get()
                value_185 = _Cell(value_184)
                return value_181(value_183, value_185)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708), (state, capture0, capture1,))
        value_186 = value_181(value_178, value_180)
        value_187 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_176, "Document.prototype", "createRange", "value", value_186, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2 = False
def fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, local_t2p_l164_eedf7b2887_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2"
    if not _by_value:
        local_t2p_l164_eedf7b2887_0 = local_t2p_l164_eedf7b2887_0._value if not local_t2p_l164_eedf7b2887_0._state else local_t2p_l164_eedf7b2887_0.get()
    global _linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2 = True
    try:
        value_2 = local_t2p_l164_eedf7b2887_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = None
            try:
                value_9 = local_t2p_l164_eedf7b2887_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_8 = value_10
            except PortableFault as value_11:
                value_7 = value_11
                value_8 = None
            if value_7 is not None:
                raise value_7
            value_8._cell(6).value = True
        else:
            pass
        value_12 = None
        try:
            value_14 = local_t2p_l164_eedf7b2887_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        if value_12 is not None:
            raise value_12
        value_13._cell(4).value = value_17
        value_18 = None
        try:
            value_20 = local_t2p_l164_eedf7b2887_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        if value_18 is not None:
            raise value_18
        value_19._cell(5).value = "none"
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91 = False
def fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l166_17780fbaaa_1 = local_t2p_l166_17780fbaaa_1._value if not local_t2p_l166_17780fbaaa_1._state else local_t2p_l166_17780fbaaa_1.get()
        local_t2p_l167_539316a31d_2 = local_t2p_l167_539316a31d_2._value if not local_t2p_l167_539316a31d_2._state else local_t2p_l167_539316a31d_2.get()
        local_t2p_l168_b0cb593167_3 = local_t2p_l168_b0cb593167_3._value if not local_t2p_l168_b0cb593167_3._state else local_t2p_l168_b0cb593167_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91 = True
    try:
        value_5 = local_t2p_l165_e9f40e69ab_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l169_cfb1510321_7 = value_7
        value_9 = local_t2p_l169_cfb1510321_7
        value_10 = local_t2p_l166_17780fbaaa_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_9, value_12, True)
        local_t2p_l170_ee05324780_13 = value_13
        value_15 = local_t2p_l170_ee05324780_13
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = local_t2p_l170_ee05324780_13
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 - 1.0
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        if value_24 < 0 or value_24 >= len(value_16.cells):
            raise PortableFault(1, None)
        value_25 = value_16.cells[value_24]
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = value_25 != 0.0
        if value_26:
            return None
        else:
            pass
        value_27 = local_t2p_l169_cfb1510321_7
        value_28 = local_t2p_l167_539316a31d_2
        value_29 = local_t2p_l166_17780fbaaa_1
        value_30 = fn_t2p_rt_browser_editable_ts_before_5754___e64b1b9e4e(state, value_27, value_28, value_29, True)
        local_t2p_l171_a234491217_30 = value_30
        value_32 = None
        try:
            value_34 = local_t2p_l165_e9f40e69ab_0
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_33 = value_35
        except PortableFault as value_36:
            value_32 = value_36
            value_33 = None
        value_37 = local_t2p_l165_e9f40e69ab_0
        value_38 = local_t2p_l171_a234491217_30
        if value_38:
            value_40 = local_t2p_l167_539316a31d_2
            value_39 = value_40
        else:
            value_41 = local_t2p_l166_17780fbaaa_1
            value_39 = value_41
        value_42 = local_t2p_l171_a234491217_30
        if value_42:
            value_44 = local_t2p_l166_17780fbaaa_1
            value_43 = value_44
        else:
            value_45 = local_t2p_l167_539316a31d_2
            value_43 = value_45
        value_46 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_37, value_39, value_43, False, True)
        if value_32 is not None:
            raise value_32
        value_33._cell(4).value = value_46
        value_47 = None
        try:
            value_49 = local_t2p_l165_e9f40e69ab_0
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_48 = value_50
        except PortableFault as value_51:
            value_47 = value_51
            value_48 = None
        value_52 = local_t2p_l168_b0cb593167_3
        value_53 = value_52
        if value_52:
            value_54 = local_t2p_l166_17780fbaaa_1
            value_55 = local_t2p_l167_539316a31d_2
            value_56 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_54, value_55, True)
            value_57 = not (value_56)
            value_53 = value_57
        if value_53:
            value_59 = local_t2p_l171_a234491217_30
            if value_59:
                value_60 = "backward"
            else:
                value_60 = "forward"
            value_58 = value_60
        else:
            value_58 = "none"
        if value_47 is not None:
            raise value_47
        value_48._cell(5).value = value_58
        value_61 = None
        try:
            value_63 = local_t2p_l165_e9f40e69ab_0
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_62 = value_64
        except PortableFault as value_65:
            value_61 = value_65
            value_62 = None
        if value_61 is not None:
            raise value_61
        value_62._cell(6).value = True
        local_t2p_l172_329f1406cf_65 = 0.0
        while True:
            value_67 = local_t2p_l172_329f1406cf_65
            value_68 = local_t2p_l170_ee05324780_13
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = len(value_69.cells)
            value_71 = int(value_70) & ((1 << 64) - 1)
            value_72 = float(value_71)
            value_73 = value_67 < value_72
            value_74 = value_73
            if not value_74:
                break
            try:
                value_75 = local_t2p_l169_cfb1510321_7
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75._value if not value_75._state else value_75.get()
                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                value_78 = local_t2p_l170_ee05324780_13
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = local_t2p_l172_329f1406cf_65
                value_81 = value_80
                if math.isnan(value_81):
                    value_81 = 0
                elif math.isinf(value_81):
                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                else:
                    value_81 = int(value_81)
                value_82 = int(value_81) & ((1 << 64) - 1)
                if value_82 < 0 or value_82 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_83 = value_79.cells[value_82]
                value_83 = value_83._value if not value_83._state else value_83.get()
                value_84 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_77, value_83, True)
                local_t2p_l173_06567c6827_84 = value_84
                value_86 = local_t2p_l173_06567c6827_84
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[2].get() if value_87._addressed & (1 << 2) else value_87._fields[2])
                value_89 = value_88 != ""
                if value_89:
                    value_90 = local_t2p_l169_cfb1510321_7
                    value_91 = local_t2p_l173_06567c6827_84
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                    value_94 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_90, value_93, True)
                    local_t2p_l174_40543aba3e_94 = value_94
                    value_96 = local_t2p_l174_40543aba3e_94
                    value_97 = value_96 == "false"
                    if value_97:
                        raise _Break()
                    else:
                        pass
                    value_98 = local_t2p_l174_40543aba3e_94
                    value_99 = value_98 == "true"
                    value_100 = value_99
                    if not value_99:
                        value_101 = local_t2p_l174_40543aba3e_94
                        value_102 = value_101 == "plaintext-only"
                        value_100 = value_102
                    if value_100:
                        value_103 = local_t2p_l165_e9f40e69ab_0
                        if value_103 is None:
                            raise PortableFault(1, None)
                        value_104 = value_103._value if not value_103._state else value_103.get()
                        value_105 = (value_104._fields[9].get() if value_104._addressed & (1 << 9) else value_104._fields[9])
                        value_106 = local_t2p_l173_06567c6827_84
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106._value if not value_106._state else value_106.get()
                        value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_109 = value_105.invoke(value_108)
                        raise _Break()
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_110 = local_t2p_l172_329f1406cf_65
                value_111 = value_110 + 1.0
                local_t2p_l172_329f1406cf_65 = value_111
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516 = False
def fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516, unit_557cc4ea44b0, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516 = True
    try:
        value_3 = local_t2p_l176_e12fe5541c_1
        value_4 = value_3 == "rangeCount"
        if value_4:
            value_5 = local_t2p_l175_9a4619eb6b_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
            value_8 = value_7.tag
            value_9 = value_8 == 7
            if value_9:
                value_10 = 1.0
            else:
                value_10 = 0.0
            value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l176_e12fe5541c_1
        value_13 = value_12 == "anchorOffset"
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l176_e12fe5541c_1
            value_16 = value_15 == "baseOffset"
            value_14 = value_16
        value_17 = value_14
        if not value_14:
            value_18 = local_t2p_l176_e12fe5541c_1
            value_19 = value_18 == "anchorNode"
            value_17 = value_19
        value_20 = value_17
        if not value_17:
            value_21 = local_t2p_l176_e12fe5541c_1
            value_22 = value_21 == "baseNode"
            value_20 = value_22
        local_t2p_l177_6943ff4e80_22 = value_20
        value_24 = local_t2p_l176_e12fe5541c_1
        value_25 = value_24 == "anchorNode"
        value_26 = value_25
        if not value_25:
            value_27 = local_t2p_l176_e12fe5541c_1
            value_28 = value_27 == "focusNode"
            value_26 = value_28
        value_29 = value_26
        if not value_26:
            value_30 = local_t2p_l176_e12fe5541c_1
            value_31 = value_30 == "baseNode"
            value_29 = value_31
        value_32 = value_29
        if not value_29:
            value_33 = local_t2p_l176_e12fe5541c_1
            value_34 = value_33 == "extentNode"
            value_32 = value_34
        local_t2p_l178_3fae759af4_34 = value_32
        value_36 = local_t2p_l175_9a4619eb6b_0
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
        value_39 = value_38.tag
        value_40 = value_39 != 7
        if value_40:
            value_41 = local_t2p_l176_e12fe5541c_1
            value_42 = value_41 == "isCollapsed"
            if value_42:
                value_43 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                return value_43
            else:
                pass
            value_44 = local_t2p_l176_e12fe5541c_1
            value_45 = value_44 == "direction"
            if value_45:
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "none", True)
                return value_46
            else:
                pass
            value_47 = local_t2p_l176_e12fe5541c_1
            value_48 = value_47 == "type"
            if value_48:
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "None", True)
                return value_49
            else:
                pass
            value_50 = local_t2p_l178_3fae759af4_34
            if value_50:
                value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_51 = value_52
            else:
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
                value_51 = value_53
            return value_51
        else:
            pass
        value_54 = local_t2p_l175_9a4619eb6b_0
        value_55 = local_t2p_l175_9a4619eb6b_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[4].get() if value_56._addressed & (1 << 4) else value_56._fields[4])
        value_58 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_54, value_57, True)
        local_t2p_l179_3f91bb9e57_58 = value_58
        value_60 = local_t2p_l179_3f91bb9e57_58
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
        value_63 = local_t2p_l179_3f91bb9e57_58
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
        value_66 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_62, value_65, True)
        local_t2p_l180_1b5db7117d_66 = value_66
        value_68 = local_t2p_l176_e12fe5541c_1
        value_69 = value_68 == "direction"
        if value_69:
            value_70 = local_t2p_l180_1b5db7117d_66
            if value_70:
                value_71 = "none"
            else:
                value_72 = local_t2p_l175_9a4619eb6b_0
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = (value_73._fields[5].get() if value_73._addressed & (1 << 5) else value_73._fields[5])
                value_71 = value_74
            value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_71, True)
            return value_75
        else:
            pass
        value_76 = local_t2p_l176_e12fe5541c_1
        value_77 = value_76 == "type"
        if value_77:
            value_78 = local_t2p_l180_1b5db7117d_66
            if value_78:
                value_79 = "Caret"
            else:
                value_79 = "Range"
            value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_79, True)
            return value_80
        else:
            pass
        value_81 = local_t2p_l176_e12fe5541c_1
        value_82 = value_81 == "isCollapsed"
        if value_82:
            value_83 = local_t2p_l180_1b5db7117d_66
            value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_83, True)
            return value_84
        else:
            pass
        value_85 = local_t2p_l177_6943ff4e80_22
        value_86 = local_t2p_l175_9a4619eb6b_0
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = (value_87._fields[5].get() if value_87._addressed & (1 << 5) else value_87._fields[5])
        value_89 = value_88 == "backward"
        value_90 = value_85 == value_89
        if value_90:
            value_92 = local_t2p_l179_3f91bb9e57_58
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
            value_91 = value_94
        else:
            value_95 = local_t2p_l179_3f91bb9e57_58
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
            value_91 = value_97
        local_t2p_l181_d33c509333_97 = value_91
        value_99 = local_t2p_l178_3fae759af4_34
        if value_99:
            value_101 = local_t2p_l175_9a4619eb6b_0
            if value_101 is None:
                raise PortableFault(1, None)
            value_102 = value_101._value if not value_101._state else value_101.get()
            value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
            value_104 = local_t2p_l181_d33c509333_97
            if value_104 is None:
                raise PortableFault(1, None)
            value_105 = value_104._value if not value_104._state else value_104.get()
            value_106 = (value_105._fields[0].get() if value_105._addressed & (1 << 0) else value_105._fields[0])
            value_107 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_103, value_106, True)
            value_100 = value_107
        else:
            value_108 = local_t2p_l181_d33c509333_97
            if value_108 is None:
                raise PortableFault(1, None)
            value_109 = value_108._value if not value_108._state else value_108.get()
            value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
            value_111 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_110, True)
            value_100 = value_111
        return value_100
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4 = False
def fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4(state, local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4"
    if not _by_value:
        local_t2p_l182_cadb927072_0 = local_t2p_l182_cadb927072_0._value if not local_t2p_l182_cadb927072_0._state else local_t2p_l182_cadb927072_0.get()
        local_t2p_l183_c8ce4b4dfb_1 = local_t2p_l183_c8ce4b4dfb_1._value if not local_t2p_l183_c8ce4b4dfb_1._state else local_t2p_l183_c8ce4b4dfb_1.get()
        local_t2p_l184_b59a86a168_2 = local_t2p_l184_b59a86a168_2._value if not local_t2p_l184_b59a86a168_2._state else local_t2p_l184_b59a86a168_2.get()
        local_t2p_l185_cf50a3ed13_3 = local_t2p_l185_cf50a3ed13_3._value if not local_t2p_l185_cf50a3ed13_3._state else local_t2p_l185_cf50a3ed13_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4, unit_4d89f1d7a209, unit_51fda80c043a, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4 = True
    try:
        value_5 = local_t2p_l182_cadb927072_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l186_9ff616a9ae_7 = value_7
        value_9 = local_t2p_l183_c8ce4b4dfb_1
        value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "Selection", value_9, True)
        local_t2p_l187_a8ac76b31e_10 = value_10
        value_12 = local_t2p_l185_cf50a3ed13_3
        value_13 = local_t2p_l184_b59a86a168_2
        value_14 = local_t2p_l187_a8ac76b31e_10
        value_15 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_12, value_13, value_14, True)
        value_16 = local_t2p_l183_c8ce4b4dfb_1
        value_17 = value_16 == "getRangeAt"
        if value_17:
            value_18 = local_t2p_l185_cf50a3ed13_3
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
            value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_22, True)
            local_t2p_l188_42f5e9db0d_23 = value_23
            value_25 = local_t2p_l188_42f5e9db0d_23
            value_26 = value_25 == 0.0
            value_27 = value_26
            if value_26:
                value_28 = local_t2p_l182_cadb927072_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                value_31 = value_30.tag
                value_32 = value_31 == 7
                value_27 = value_32
            if value_27:
                value_33 = local_t2p_l182_cadb927072_0
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[4].get() if value_34._addressed & (1 << 4) else value_34._fields[4])
                raise _Return(value_35)
            else:
                pass
            value_36 = local_t2p_l186_9ff616a9ae_7
            value_37 = local_t2p_l187_a8ac76b31e_10
            value_38 = local_t2p_l188_42f5e9db0d_23
            local_t2p_l189_8a5c294126_38 = value_38
            value_40 = local_t2p_l189_8a5c294126_38
            value_41 = value_40 == 0.0
            if value_41:
                value_42 = "0"
            else:
                value_43 = local_t2p_l189_8a5c294126_38
                value_44 = _t2p_float_text(value_43, 64, "Decimal")
                value_42 = value_44
            value_45 = value_42
            value_46 = value_37 + value_45
            value_47 = value_46 + " is not a valid index."
            value_48 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_36, "IndexSizeError", value_47, True)
            raise _Thrown("_exception_e18b50ad06c684", value_48, True)
        else:
            pass
        value_49 = local_t2p_l183_c8ce4b4dfb_1
        value_50 = value_49 == "toString"
        if value_50:
            value_51 = local_t2p_l182_cadb927072_0
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
            value_54 = value_53.tag
            value_55 = value_54 == 7
            if value_55:
                value_57 = local_t2p_l182_cadb927072_0
                value_58 = local_t2p_l182_cadb927072_0
                value_59 = local_t2p_l182_cadb927072_0
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                value_62 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_58, value_61, True)
                value_63 = fn_t2p_rt_browser_editable_ts_readText_9113_906bcd363d(state, value_57, value_62, True)
                value_56 = value_63
            else:
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "", True)
                value_56 = value_64
            raise _Return(value_56)
        else:
            pass
        value_65 = local_t2p_l183_c8ce4b4dfb_1
        value_66 = value_65 == "getComposedRanges"
        if value_66:
            value_67 = _Vector([], 0)
            local_t2p_l190_f685e4f0ec_67 = _Cell(value_67)
            value_69 = local_t2p_l190_f685e4f0ec_67
            value_70 = value_69
            local_t2p_l191_cb775d94fb_70 = value_70
            value_72 = local_t2p_l182_cadb927072_0
            if value_72 is None:
                raise PortableFault(1, None)
            value_73 = value_72._value if not value_72._state else value_72.get()
            value_74 = (value_73._fields[4].get() if value_73._addressed & (1 << 4) else value_73._fields[4])
            value_75 = value_74.tag
            value_76 = value_75 == 7
            if value_76:
                value_77 = local_t2p_l182_cadb927072_0
                value_78 = local_t2p_l182_cadb927072_0
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                value_81 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_77, value_80, True)
                local_t2p_l192_b4c235048b_81 = value_81
                value_83 = local_t2p_l191_cb775d94fb_70
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = local_t2p_l182_cadb927072_0
                value_86 = local_t2p_l192_b4c235048b_81
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                value_89 = local_t2p_l192_b4c235048b_81
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                value_92 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_85, value_88, value_91, True, True)
                value_93 = value_84.capacity
                try:
                    value_84.cells.append(_Cell(value_92))
                    value_94 = len(value_84.cells)
                    value_84.capacity = value_93 if value_94 <= value_93 else max(value_94, max(1, value_93 * 2))
                    if value_84.capacity != value_93:
                        value_84.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            else:
                pass
            value_95 = local_t2p_l191_cb775d94fb_70
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_95, True)
            raise _Return(value_96)
        else:
            pass
        value_97 = local_t2p_l183_c8ce4b4dfb_1
        value_98 = value_97 == "empty"
        value_99 = value_98
        if not value_98:
            value_100 = local_t2p_l183_c8ce4b4dfb_1
            value_101 = value_100 == "removeAllRanges"
            value_99 = value_101
        if value_99:
            value_102 = local_t2p_l182_cadb927072_0
            value_103 = fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, value_102, True)
            value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_104)
        else:
            pass
        value_105 = local_t2p_l183_c8ce4b4dfb_1
        value_106 = value_105 == "addRange"
        value_107 = value_106
        if not value_106:
            value_108 = local_t2p_l183_c8ce4b4dfb_1
            value_109 = value_108 == "removeRange"
            value_107 = value_109
        if value_107:
            value_110 = local_t2p_l182_cadb927072_0
            value_111 = local_t2p_l185_cf50a3ed13_3
            if value_111 is None:
                raise PortableFault(1, None)
            value_112 = value_111._value if not value_111._state else value_111.get()
            value_113 = 0.0
            if math.isnan(value_113):
                value_113 = 0
            elif math.isinf(value_113):
                value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
            else:
                value_113 = int(value_113)
            value_114 = int(value_113) & ((1 << 64) - 1)
            if value_114 < 0 or value_114 >= len(value_112.cells):
                raise PortableFault(1, None)
            value_115 = value_112.cells[value_114]
            value_115 = value_115._value if not value_115._state else value_115.get()
            value_116 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_110, value_115, True)
            local_t2p_l193_447a231ebb_116 = value_116
            value_118 = local_t2p_l193_447a231ebb_116
            if value_118 is None:
                raise PortableFault(1, None)
            value_119 = value_118._value if not value_118._state else value_118.get()
            value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
            if value_120:
                value_121 = local_t2p_l187_a8ac76b31e_10
                value_122 = value_121 + "parameter 1 is not of type 'Range'."
                value_123 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_122, True)
                raise _Return(value_123)
            else:
                pass
            value_124 = local_t2p_l183_c8ce4b4dfb_1
            value_125 = value_124 == "removeRange"
            if value_125:
                value_126 = local_t2p_l182_cadb927072_0
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = (value_127._fields[4].get() if value_127._addressed & (1 << 4) else value_127._fields[4])
                value_129 = local_t2p_l185_cf50a3ed13_3
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129._value if not value_129._state else value_129.get()
                value_131 = 0.0
                if math.isnan(value_131):
                    value_131 = 0
                elif math.isinf(value_131):
                    value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                else:
                    value_131 = int(value_131)
                value_132 = int(value_131) & ((1 << 64) - 1)
                if value_132 < 0 or value_132 >= len(value_130.cells):
                    raise PortableFault(1, None)
                value_133 = value_130.cells[value_132]
                value_133 = value_133._value if not value_133._state else value_133.get()
                value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_128, value_133, True)
                value_135 = not (value_134)
                if value_135:
                    def value_136():
                        nonlocal local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l187_a8ac76b31e_10
                        value_137 = local_t2p_l186_9ff616a9ae_7
                        value_138 = local_t2p_l187_a8ac76b31e_10
                        value_139 = value_138 + "The given range is not in selection."
                        value_140 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_137, "NotFoundError", value_139, True)
                        raise _Thrown("_exception_e18b50ad06c684", value_140, True)
                    value_136()
                else:
                    pass
                value_141 = local_t2p_l182_cadb927072_0
                value_142 = fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, value_141, True)
            else:
                value_143 = local_t2p_l182_cadb927072_0
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_145 = (value_144._fields[4].get() if value_144._addressed & (1 << 4) else value_144._fields[4])
                value_146 = value_145.tag
                value_147 = value_146 != 7
                if value_147:
                    def value_148():
                        nonlocal local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l187_a8ac76b31e_10
                        value_149 = local_t2p_l186_9ff616a9ae_7
                        value_150 = local_t2p_l193_447a231ebb_116
                        if value_150 is None:
                            raise PortableFault(1, None)
                        value_151 = value_150._value if not value_150._state else value_150.get()
                        value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152._value if not value_152._state else value_152.get()
                        value_154 = (value_153._fields[0].get() if value_153._addressed & (1 << 0) else value_153._fields[0])
                        value_155 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_149, value_154, True)
                        local_t2p_l194_cfeac37c04_155 = value_155
                        value_157 = local_t2p_l194_cfeac37c04_155
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157._value if not value_157._state else value_157.get()
                        value_159 = local_t2p_l194_cfeac37c04_155
                        if value_159 is None:
                            raise PortableFault(1, None)
                        value_160 = value_159._value if not value_159._state else value_159.get()
                        value_161 = len(value_160.cells)
                        value_162 = int(value_161) & ((1 << 64) - 1)
                        value_163 = float(value_162)
                        value_164 = value_163 - 1.0
                        value_165 = value_164
                        if math.isnan(value_165):
                            value_165 = 0
                        elif math.isinf(value_165):
                            value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                        else:
                            value_165 = int(value_165)
                        value_166 = int(value_165) & ((1 << 64) - 1)
                        if value_166 < 0 or value_166 >= len(value_158.cells):
                            raise PortableFault(1, None)
                        value_167 = value_158.cells[value_166]
                        value_167 = value_167._value if not value_167._state else value_167.get()
                        value_168 = value_167 == 0.0
                        if value_168:
                            value_169 = None
                            try:
                                value_171 = local_t2p_l182_cadb927072_0
                                if value_171 is None:
                                    raise PortableFault(1, None)
                                value_172 = value_171._value if not value_171._state else value_171.get()
                                value_170 = value_172
                            except PortableFault as value_173:
                                value_169 = value_173
                                value_170 = None
                            value_174 = local_t2p_l185_cf50a3ed13_3
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_175 = value_174._value if not value_174._state else value_174.get()
                            value_176 = 0.0
                            if math.isnan(value_176):
                                value_176 = 0
                            elif math.isinf(value_176):
                                value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                            else:
                                value_176 = int(value_176)
                            value_177 = int(value_176) & ((1 << 64) - 1)
                            if value_177 < 0 or value_177 >= len(value_175.cells):
                                raise PortableFault(1, None)
                            value_178 = value_175.cells[value_177]
                            value_178 = value_178._value if not value_178._state else value_178.get()
                            if value_169 is not None:
                                raise value_169
                            value_170._cell(4).value = value_178
                            value_179 = None
                            try:
                                value_181 = local_t2p_l182_cadb927072_0
                                if value_181 is None:
                                    raise PortableFault(1, None)
                                value_182 = value_181._value if not value_181._state else value_181.get()
                                value_180 = value_182
                            except PortableFault as value_183:
                                value_179 = value_183
                                value_180 = None
                            if value_179 is not None:
                                raise value_179
                            value_180._cell(6).value = True
                            value_184 = None
                            try:
                                value_186 = local_t2p_l182_cadb927072_0
                                if value_186 is None:
                                    raise PortableFault(1, None)
                                value_187 = value_186._value if not value_186._state else value_186.get()
                                value_185 = value_187
                            except PortableFault as value_188:
                                value_184 = value_188
                                value_185 = None
                            if value_184 is not None:
                                raise value_184
                            value_185._cell(5).value = "none"
                        else:
                            pass
                    value_148()
                else:
                    pass
            value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_189)
        else:
            pass
        value_190 = local_t2p_l183_c8ce4b4dfb_1
        value_191 = value_190 == "collapseToStart"
        value_192 = value_191
        if not value_191:
            value_193 = local_t2p_l183_c8ce4b4dfb_1
            value_194 = value_193 == "collapseToEnd"
            value_192 = value_194
        if value_192:
            value_195 = local_t2p_l182_cadb927072_0
            if value_195 is None:
                raise PortableFault(1, None)
            value_196 = value_195._value if not value_195._state else value_195.get()
            value_197 = (value_196._fields[4].get() if value_196._addressed & (1 << 4) else value_196._fields[4])
            value_198 = value_197.tag
            value_199 = value_198 != 7
            if value_199:
                value_200 = local_t2p_l186_9ff616a9ae_7
                value_201 = local_t2p_l187_a8ac76b31e_10
                value_202 = value_201 + "There is no selection."
                value_203 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_200, "InvalidStateError", value_202, True)
                raise _Thrown("_exception_e18b50ad06c684", value_203, True)
            else:
                pass
            value_204 = local_t2p_l182_cadb927072_0
            value_205 = local_t2p_l182_cadb927072_0
            if value_205 is None:
                raise PortableFault(1, None)
            value_206 = value_205._value if not value_205._state else value_205.get()
            value_207 = (value_206._fields[4].get() if value_206._addressed & (1 << 4) else value_206._fields[4])
            value_208 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_204, value_207, True)
            local_t2p_l195_c327a541d6_208 = value_208
            value_210 = local_t2p_l183_c8ce4b4dfb_1
            value_211 = value_210 == "collapseToStart"
            if value_211:
                value_213 = local_t2p_l195_c327a541d6_208
                if value_213 is None:
                    raise PortableFault(1, None)
                value_214 = value_213._value if not value_213._state else value_213.get()
                value_215 = (value_214._fields[0].get() if value_214._addressed & (1 << 0) else value_214._fields[0])
                value_212 = value_215
            else:
                value_216 = local_t2p_l195_c327a541d6_208
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216._value if not value_216._state else value_216.get()
                value_218 = (value_217._fields[1].get() if value_217._addressed & (1 << 1) else value_217._fields[1])
                value_212 = value_218
            local_t2p_l196_c7afb23433_218 = value_212
            value_220 = local_t2p_l182_cadb927072_0
            value_221 = local_t2p_l196_c7afb23433_218
            value_222 = local_t2p_l196_c7afb23433_218
            value_223 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_220, value_221, value_222, False, True)
            value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_224)
        else:
            pass
        value_225 = local_t2p_l183_c8ce4b4dfb_1
        value_226 = value_225 == "collapse"
        value_227 = value_226
        if not value_226:
            value_228 = local_t2p_l183_c8ce4b4dfb_1
            value_229 = value_228 == "setPosition"
            value_227 = value_229
        value_230 = value_227
        if value_227:
            value_231 = local_t2p_l185_cf50a3ed13_3
            if value_231 is None:
                raise PortableFault(1, None)
            value_232 = value_231._value if not value_231._state else value_231.get()
            value_233 = 0.0
            if math.isnan(value_233):
                value_233 = 0
            elif math.isinf(value_233):
                value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
            else:
                value_233 = int(value_233)
            value_234 = int(value_233) & ((1 << 64) - 1)
            if value_234 < 0 or value_234 >= len(value_232.cells):
                raise PortableFault(1, None)
            value_235 = value_232.cells[value_234]
            value_235 = value_235._value if not value_235._state else value_235.get()
            value_236 = value_235.tag
            value_237 = value_236 == 1
            value_238 = value_237
            if not value_237:
                value_239 = local_t2p_l185_cf50a3ed13_3
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239._value if not value_239._state else value_239.get()
                value_241 = 0.0
                if math.isnan(value_241):
                    value_241 = 0
                elif math.isinf(value_241):
                    value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                else:
                    value_241 = int(value_241)
                value_242 = int(value_241) & ((1 << 64) - 1)
                if value_242 < 0 or value_242 >= len(value_240.cells):
                    raise PortableFault(1, None)
                value_243 = value_240.cells[value_242]
                value_243 = value_243._value if not value_243._state else value_243.get()
                value_244 = value_243.tag
                value_245 = value_244 == 0
                value_238 = value_245
            value_230 = value_238
        if value_230:
            value_246 = local_t2p_l182_cadb927072_0
            value_247 = fn_t2p_rt_browser_editable_ts_empty_14806___d835099ed2(state, value_246, True)
            value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_248)
        else:
            pass
        value_249 = local_t2p_l186_9ff616a9ae_7
        value_250 = local_t2p_l185_cf50a3ed13_3
        if value_250 is None:
            raise PortableFault(1, None)
        value_251 = value_250._value if not value_250._state else value_250.get()
        value_252 = 0.0
        if math.isnan(value_252):
            value_252 = 0
        elif math.isinf(value_252):
            value_252 = ((1 << 64) - 1) if value_252 > 0 else 0
        else:
            value_252 = int(value_252)
        value_253 = int(value_252) & ((1 << 64) - 1)
        if value_253 < 0 or value_253 >= len(value_251.cells):
            raise PortableFault(1, None)
        value_254 = value_251.cells[value_253]
        value_254 = value_254._value if not value_254._state else value_254.get()
        value_255 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_249, value_254, "Node", True)
        local_t2p_l197_205f8a75d2_255 = value_255
        value_257 = local_t2p_l186_9ff616a9ae_7
        value_258 = local_t2p_l197_205f8a75d2_255
        value_259 = local_t2p_l185_cf50a3ed13_3
        if value_259 is None:
            raise PortableFault(1, None)
        value_260 = value_259._value if not value_259._state else value_259.get()
        value_261 = len(value_260.cells)
        value_262 = int(value_261) & ((1 << 64) - 1)
        value_263 = float(value_262)
        value_264 = value_263 < 2.0
        if value_264:
            value_265 = 0.0
        else:
            value_266 = local_t2p_l185_cf50a3ed13_3
            if value_266 is None:
                raise PortableFault(1, None)
            value_267 = value_266._value if not value_266._state else value_266.get()
            value_268 = 1.0
            if math.isnan(value_268):
                value_268 = 0
            elif math.isinf(value_268):
                value_268 = ((1 << 64) - 1) if value_268 > 0 else 0
            else:
                value_268 = int(value_268)
            value_269 = int(value_268) & ((1 << 64) - 1)
            if value_269 < 0 or value_269 >= len(value_267.cells):
                raise PortableFault(1, None)
            value_270 = value_267.cells[value_269]
            value_270 = value_270._value if not value_270._state else value_270.get()
            value_271 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_270, True)
            value_265 = value_271
        value_272 = local_t2p_l187_a8ac76b31e_10
        value_273 = fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, value_257, value_258, value_265, value_272, True)
        local_t2p_l198_da5bf2b888_273 = value_273
        value_275 = local_t2p_l183_c8ce4b4dfb_1
        value_276 = value_275 == "setBaseAndExtent"
        if value_276:
            value_277 = local_t2p_l186_9ff616a9ae_7
            value_278 = local_t2p_l186_9ff616a9ae_7
            value_279 = local_t2p_l185_cf50a3ed13_3
            if value_279 is None:
                raise PortableFault(1, None)
            value_280 = value_279._value if not value_279._state else value_279.get()
            value_281 = 2.0
            if math.isnan(value_281):
                value_281 = 0
            elif math.isinf(value_281):
                value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
            else:
                value_281 = int(value_281)
            value_282 = int(value_281) & ((1 << 64) - 1)
            if value_282 < 0 or value_282 >= len(value_280.cells):
                raise PortableFault(1, None)
            value_283 = value_280.cells[value_282]
            value_283 = value_283._value if not value_283._state else value_283.get()
            value_284 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_278, value_283, "Node", True)
            value_285 = local_t2p_l185_cf50a3ed13_3
            if value_285 is None:
                raise PortableFault(1, None)
            value_286 = value_285._value if not value_285._state else value_285.get()
            value_287 = 3.0
            if math.isnan(value_287):
                value_287 = 0
            elif math.isinf(value_287):
                value_287 = ((1 << 64) - 1) if value_287 > 0 else 0
            else:
                value_287 = int(value_287)
            value_288 = int(value_287) & ((1 << 64) - 1)
            if value_288 < 0 or value_288 >= len(value_286.cells):
                raise PortableFault(1, None)
            value_289 = value_286.cells[value_288]
            value_289 = value_289._value if not value_289._state else value_289.get()
            value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_289, True)
            value_291 = local_t2p_l187_a8ac76b31e_10
            value_292 = fn_t2p_rt_browser_editable_ts_point_4760____31b33e6531(state, value_277, value_284, value_290, value_291, True)
            local_t2p_l199_7c77063e68_292 = value_292
            value_294 = local_t2p_l186_9ff616a9ae_7
            value_295 = local_t2p_l198_da5bf2b888_273
            value_296 = local_t2p_l199_7c77063e68_292
            value_297 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_294, value_295, value_296, True)
            value_298 = value_297 >= 0.0
            if value_298:
                value_299 = local_t2p_l182_cadb927072_0
                value_300 = local_t2p_l198_da5bf2b888_273
                value_301 = local_t2p_l199_7c77063e68_292
                value_302 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_299, value_300, value_301, True, True)
            else:
                pass
        else:
            value_303 = local_t2p_l183_c8ce4b4dfb_1
            value_304 = value_303 == "selectAllChildren"
            if value_304:
                value_305 = local_t2p_l197_205f8a75d2_255
                value_306 = local_t2p_l186_9ff616a9ae_7
                value_307 = local_t2p_l197_205f8a75d2_255
                value_308 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_306, value_307, True)
                value_309 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_305, value_308)
                local_t2p_l200_41909c15b8_309 = _Cell(value_309)
                value_311 = local_t2p_l200_41909c15b8_309
                value_312 = value_311
                local_t2p_l201_6cec617665_312 = value_312
                value_314 = local_t2p_l182_cadb927072_0
                value_315 = local_t2p_l198_da5bf2b888_273
                value_316 = local_t2p_l201_6cec617665_312
                value_317 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_314, value_315, value_316, True, True)
            else:
                value_318 = local_t2p_l183_c8ce4b4dfb_1
                value_319 = value_318 == "extend"
                if value_319:
                    value_320 = local_t2p_l182_cadb927072_0
                    if value_320 is None:
                        raise PortableFault(1, None)
                    value_321 = value_320._value if not value_320._state else value_320.get()
                    value_322 = (value_321._fields[4].get() if value_321._addressed & (1 << 4) else value_321._fields[4])
                    value_323 = value_322.tag
                    value_324 = value_323 != 7
                    if value_324:
                        def value_325():
                            nonlocal local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l187_a8ac76b31e_10, local_t2p_l197_205f8a75d2_255
                            value_326 = local_t2p_l186_9ff616a9ae_7
                            value_327 = local_t2p_l187_a8ac76b31e_10
                            value_328 = value_327 + "There is no selection."
                            value_329 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_326, "InvalidStateError", value_328, True)
                            raise _Thrown("_exception_e18b50ad06c684", value_329, True)
                        value_325()
                    else:
                        pass
                    value_330 = local_t2p_l182_cadb927072_0
                    value_331 = local_t2p_l182_cadb927072_0
                    if value_331 is None:
                        raise PortableFault(1, None)
                    value_332 = value_331._value if not value_331._state else value_331.get()
                    value_333 = (value_332._fields[4].get() if value_332._addressed & (1 << 4) else value_332._fields[4])
                    value_334 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_330, value_333, True)
                    local_t2p_l202_29620d5fd4_334 = value_334
                    value_336 = local_t2p_l182_cadb927072_0
                    if value_336 is None:
                        raise PortableFault(1, None)
                    value_337 = value_336._value if not value_336._state else value_336.get()
                    value_338 = (value_337._fields[5].get() if value_337._addressed & (1 << 5) else value_337._fields[5])
                    value_339 = value_338 == "backward"
                    if value_339:
                        value_341 = local_t2p_l202_29620d5fd4_334
                        if value_341 is None:
                            raise PortableFault(1, None)
                        value_342 = value_341._value if not value_341._state else value_341.get()
                        value_343 = (value_342._fields[1].get() if value_342._addressed & (1 << 1) else value_342._fields[1])
                        value_340 = value_343
                    else:
                        value_344 = local_t2p_l202_29620d5fd4_334
                        if value_344 is None:
                            raise PortableFault(1, None)
                        value_345 = value_344._value if not value_344._state else value_344.get()
                        value_346 = (value_345._fields[0].get() if value_345._addressed & (1 << 0) else value_345._fields[0])
                        value_340 = value_346
                    local_t2p_l203_4e0e49947a_346 = value_340
                    value_348 = local_t2p_l186_9ff616a9ae_7
                    value_349 = local_t2p_l198_da5bf2b888_273
                    value_350 = local_t2p_l203_4e0e49947a_346
                    value_351 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_348, value_349, value_350, True)
                    value_352 = value_351 >= 0.0
                    if value_352:
                        def value_353():
                            nonlocal local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, local_t2p_l184_b59a86a168_2, local_t2p_l185_cf50a3ed13_3, local_t2p_l187_a8ac76b31e_10, local_t2p_l197_205f8a75d2_255
                            value_354 = local_t2p_l182_cadb927072_0
                            value_355 = local_t2p_l203_4e0e49947a_346
                            value_356 = local_t2p_l198_da5bf2b888_273
                            value_357 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_354, value_355, value_356, True, True)
                        value_353()
                    else:
                        pass
                else:
                    value_358 = local_t2p_l182_cadb927072_0
                    value_359 = local_t2p_l198_da5bf2b888_273
                    value_360 = local_t2p_l198_da5bf2b888_273
                    value_361 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_358, value_359, value_360, False, True)
        value_362 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_362)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa = False
def fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa, unit_1b146fe98089, unit_51fda80c043a, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_bindSelection_beeabff7aa = True
    try:
        value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_3, True)
        value_5 = _Vector([], 0)
        local_t2p_l206_5d7f623191_5 = _Cell(value_5)
        value_7 = local_t2p_l206_5d7f623191_5
        value_8 = value_7
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_4, "AbstractRange.prototype", value_8, True)
        local_t2p_l207_f203ca8f52_9 = value_9
        value_11 = local_t2p_l207_f203ca8f52_9
        value_12 = [_Cell(item) for item in ("getClientRects", "setStartAfter", "setStartBefore", "setEndAfter", "setEndBefore", "compareBoundaryPoints", "comparePoint", "cloneContents", "deleteContents", "extractContents", "insertNode", "intersectsNode", "createContextualFragment", "isPointInRange", "surroundContents", "expand",)]
        value_13 = _Vector(value_12, 16)
        local_t2p_l208_22c452a454_13 = _Cell(value_13)
        value_15 = local_t2p_l208_22c452a454_13
        value_16 = value_15
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_11, "Range.prototype", value_16, True)
        local_t2p_l209_724b6680cc_17 = value_17
        value_19 = local_t2p_l207_f203ca8f52_9
        value_20 = _Vector([], 0)
        local_t2p_l210_0f00f135c2_20 = _Cell(value_20)
        value_22 = local_t2p_l210_0f00f135c2_20
        value_23 = value_22
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_19, "StaticRange.prototype", value_23, True)
        local_t2p_l211_804722c2e7_24 = value_24
        value_26 = local_t2p_l204_5d2babe075_0
        value_27 = local_t2p_l209_724b6680cc_17
        value_28 = local_t2p_l211_804722c2e7_24
        value_29 = _WeakMap(state._heap)
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_31 = _Vector([], 0)
        local_t2p_l212_c44a312e45_31 = _Cell(value_31)
        value_33 = local_t2p_l212_c44a312e45_31
        value_34 = value_33
        value_35 = Type_t2p_rt_browser_editable_ts_HistoryCell_3_0eb0c8d965(value_34)
        local_t2p_l213_82c75efeee_35 = _Cell(value_35)
        value_37 = local_t2p_l213_82c75efeee_35
        value_38 = value_37
        value_39 = local_t2p_l205_1523613f66_1
        value_40 = Type_t2p_rt_browser_editable_ts_SelectionStat_46bc2071fd(value_26, value_27, value_28, value_29, value_30, "none", False, value_38, False, value_39)
        local_t2p_l214_0cab2ba1c0_40 = _Cell(value_40)
        value_42 = local_t2p_l214_0cab2ba1c0_40
        value_43 = value_42
        local_t2p_l215_d22d0faa12_43 = value_43
        value_45 = local_t2p_l215_d22d0faa12_43
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l216_8c17a7d239_47 = _Cell(value_47)
        value_49 = local_t2p_l216_8c17a7d239_47
        value_50 = value_49
        local_t2p_l217_b4ca42f6f8_50 = value_50
        value_52 = state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = local_t2p_l204_5d2babe075_0
        value_54 = local_t2p_l217_b4ca42f6f8_50
        if not isinstance(value_52, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_52.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
        value_52.set_entry(value_53, value_54)
        value_55 = local_t2p_l204_5d2babe075_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
        local_t2p_l218_d0778f7314_59 = value_59
        value_61 = None
        try:
            value_63 = local_t2p_l204_5d2babe075_0
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_62 = value_66
        except PortableFault as value_67:
            value_61 = value_67
            value_62 = None
        value_68 = local_t2p_l215_d22d0faa12_43
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l218_d0778f7314_59
        value_71 = _Cell(value_70)
        def value_72(capture0, capture1):
            def invoke(argument2):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_73 = capture0._value if not capture0._state else capture0.get()
                value_74 = _Cell(value_73)
                value_75 = capture1._value if not capture1._state else capture1.get()
                value_76 = value_75.clone() if value_75 is not None else None
                value_77 = _Cell(value_76)
                return value_72(value_74, value_77)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7), (state, capture0, capture1,))
        value_78 = value_72(value_69, value_71)
        if value_61 is not None:
            raise value_61
        value_62._cell(0).value = value_78
        value_79 = local_t2p_l215_d22d0faa12_43
        value_80 = local_t2p_l207_f203ca8f52_9
        value_81 = fn_t2p_rt_browser_editable_ts_interfaces_12_87e494a29d(state, value_79, value_80, True)
        def value_82():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_82()
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890), (state, ))
        value_83 = value_82()
        def value_84():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_84()
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6), (state, ))
        value_85 = value_84()
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceHostFunction_8458_a18feb11c4(state, "Selection", 0.0, value_83, value_85, "function Selection() { [native code] }", True)
        local_t2p_l219_02df5149c4_86 = value_86
        value_88 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_88 = value_88._value if not value_88._state else value_88.get()
        value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_88, True)
        value_90 = _Cell("containsNode")
        value_91 = _Cell("deleteFromDocument")
        value_92 = _Cell("modify")
        value_93 = _Vector([value_90, value_91, value_92], 3)
        local_t2p_l220_e44eb8cb0e_93 = _Cell(value_93)
        value_95 = local_t2p_l220_e44eb8cb0e_93
        value_96 = value_95
        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_89, "Selection.prototype", value_96, True)
        local_t2p_l221_d6c300ab65_97 = value_97
        value_99 = local_t2p_l221_d6c300ab65_97
        value_100 = _Vector([], 0)
        local_t2p_l222_6f0d581dde_100 = _Cell(value_100)
        value_102 = local_t2p_l222_6f0d581dde_100
        value_103 = value_102
        value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_99, "Selection", value_103, True)
        local_t2p_l223_5ab93ccfa9_104 = value_104
        value_106 = local_t2p_l204_5d2babe075_0
        if value_106 is None:
            raise PortableFault(1, None)
        value_107 = value_106._value if not value_106._state else value_106.get()
        value_108 = (value_107._fields[6].get() if value_107._addressed & (1 << 6) else value_107._fields[6])
        local_t2p_l224_cf6aece5de_108 = value_108
        value_110 = local_t2p_l223_5ab93ccfa9_104
        value_111 = value_110.tag
        value_112 = value_111 != 7
        value_113 = value_112
        if not value_112:
            value_114 = local_t2p_l224_cf6aece5de_108
            value_115 = value_114.tag
            value_116 = value_115 != 7
            value_113 = value_116
        if value_113:
            value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: selection requires its document window", True)
            return None
        else:
            pass
        value_118 = local_t2p_l204_5d2babe075_0
        value_119 = local_t2p_l221_d6c300ab65_97
        value_120 = local_t2p_l219_02df5149c4_86
        value_121 = fn_t2p_rt_browser_editable_ts_expose_10040__a857d1c5c7(state, value_118, "Selection", value_119, value_120, True)
        value_122 = local_t2p_l223_5ab93ccfa9_104
        value_123 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_124 = _Cell(value_123)
        value_125 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
        value_126 = _Cell(value_125)
        value_127 = _Vector([value_124, value_126], 2)
        local_t2p_l225_a8efe57cb0_127 = _Cell(value_127)
        value_129 = local_t2p_l225_a8efe57cb0_127
        value_130 = value_129
        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_122, value_130, True)
        value_132 = None
        try:
            value_134 = local_t2p_l223_5ab93ccfa9_104
            if value_134.tag != 7:
                raise PortableFault(1, None)
            value_135 = (value_134._payload[0] if type(value_134._payload) is tuple else value_134._payload[0].get())
            if value_135 is None:
                raise PortableFault(1, None)
            value_136 = value_135._value if not value_135._state else value_135.get()
            value_133 = value_136
        except PortableFault as value_137:
            value_132 = value_137
            value_133 = None
        if value_132 is not None:
            raise value_132
        value_133._cell(10).value = True
        value_138 = [_Cell(item) for item in ("anchorNode", "anchorOffset", "focusNode", "focusOffset", "baseNode", "baseOffset", "extentNode", "extentOffset", "isCollapsed", "rangeCount", "type", "direction",)]
        value_139 = _Vector(value_138, 12)
        local_t2p_l226_6c9e9c148d_139 = _Cell(value_139)
        value_141 = local_t2p_l226_6c9e9c148d_139
        value_142 = value_141
        local_t2p_l227_2d4d13c241_142 = value_142
        local_t2p_l228_6a7fb1bc94_143 = 0.0
        while True:
            value_145 = local_t2p_l228_6a7fb1bc94_143
            value_146 = local_t2p_l227_2d4d13c241_142
            if value_146 is None:
                raise PortableFault(1, None)
            value_147 = value_146._value if not value_146._state else value_146.get()
            value_148 = len(value_147.cells)
            value_149 = int(value_148) & ((1 << 64) - 1)
            value_150 = float(value_149)
            value_151 = value_145 < value_150
            value_152 = value_151
            if not value_152:
                break
            try:
                value_153 = local_t2p_l227_2d4d13c241_142
                if value_153 is None:
                    raise PortableFault(1, None)
                value_154 = value_153._value if not value_153._state else value_153.get()
                value_155 = local_t2p_l228_6a7fb1bc94_143
                value_156 = value_155
                if math.isnan(value_156):
                    value_156 = 0
                elif math.isinf(value_156):
                    value_156 = ((1 << 64) - 1) if value_156 > 0 else 0
                else:
                    value_156 = int(value_156)
                value_157 = int(value_156) & ((1 << 64) - 1)
                if value_157 < 0 or value_157 >= len(value_154.cells):
                    raise PortableFault(1, None)
                value_158 = value_154.cells[value_157]
                value_158 = value_158._value if not value_158._state else value_158.get()
                local_t2p_l229_5aaa784563_158 = value_158
                value_160 = local_t2p_l221_d6c300ab65_97
                value_161 = local_t2p_l229_5aaa784563_158
                value_162 = local_t2p_l215_d22d0faa12_43
                value_163 = _Cell(value_162)
                value_164 = local_t2p_l223_5ab93ccfa9_104
                value_165 = _Cell(value_164)
                value_166 = local_t2p_l229_5aaa784563_158
                value_167 = _Cell(value_166)
                def value_168(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_169 = capture0._value if not capture0._state else capture0.get()
                        value_170 = _Cell(value_169)
                        value_171 = capture1._value if not capture1._state else capture1.get()
                        value_172 = _storage._copy_e18b50ad06c684(value_171, True)
                        value_173 = _Cell(value_172)
                        value_174 = capture2._value if not capture2._state else capture2.get()
                        value_175 = _Cell(value_174)
                        return value_168(value_170, value_173, value_175)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b), (state, capture0, capture1, capture2,))
                value_176 = value_168(value_163, value_165, value_167)
                value_177 = fn_t2p_rt_browser_editable_ts_field_9321____16c3e5335e(state, value_160, value_161, value_176, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_178 = local_t2p_l228_6a7fb1bc94_143
                value_179 = value_178 + 1.0
                local_t2p_l228_6a7fb1bc94_143 = value_179
            except _Continue:
                continue
            except _Break:
                break
        value_180 = [_Cell(item) for item in ("getRangeAt", "removeRange", "addRange", "collapse", "setPosition", "extend", "selectAllChildren", "setBaseAndExtent", "collapseToStart", "collapseToEnd", "removeAllRanges", "empty", "getComposedRanges", "toString",)]
        value_181 = _Vector(value_180, 14)
        local_t2p_l230_8e22a7c75d_181 = _Cell(value_181)
        value_183 = local_t2p_l230_8e22a7c75d_181
        value_184 = value_183
        local_t2p_l231_a364d5672e_184 = value_184
        local_t2p_l232_30d45adcf1_185 = 0.0
        while True:
            value_187 = local_t2p_l232_30d45adcf1_185
            value_188 = local_t2p_l231_a364d5672e_184
            if value_188 is None:
                raise PortableFault(1, None)
            value_189 = value_188._value if not value_188._state else value_188.get()
            value_190 = len(value_189.cells)
            value_191 = int(value_190) & ((1 << 64) - 1)
            value_192 = float(value_191)
            value_193 = value_187 < value_192
            value_194 = value_193
            if not value_194:
                break
            try:
                value_195 = local_t2p_l231_a364d5672e_184
                if value_195 is None:
                    raise PortableFault(1, None)
                value_196 = value_195._value if not value_195._state else value_195.get()
                value_197 = local_t2p_l232_30d45adcf1_185
                value_198 = value_197
                if math.isnan(value_198):
                    value_198 = 0
                elif math.isinf(value_198):
                    value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                else:
                    value_198 = int(value_198)
                value_199 = int(value_198) & ((1 << 64) - 1)
                if value_199 < 0 or value_199 >= len(value_196.cells):
                    raise PortableFault(1, None)
                value_200 = value_196.cells[value_199]
                value_200 = value_200._value if not value_200._state else value_200.get()
                local_t2p_l233_e0ea624ee3_200 = value_200
                value_202 = local_t2p_l232_30d45adcf1_185
                value_203 = value_202 < 7.0
                if value_203:
                    value_204 = 1.0
                else:
                    value_205 = local_t2p_l232_30d45adcf1_185
                    value_206 = value_205 == 7.0
                    if value_206:
                        value_207 = 4.0
                    else:
                        value_207 = 0.0
                    value_204 = value_207
                local_t2p_l234_99f8724dff_207 = value_204
                value_209 = local_t2p_l221_d6c300ab65_97
                value_210 = local_t2p_l233_e0ea624ee3_200
                value_211 = local_t2p_l234_99f8724dff_207
                value_212 = local_t2p_l215_d22d0faa12_43
                value_213 = _Cell(value_212)
                value_214 = local_t2p_l223_5ab93ccfa9_104
                value_215 = _Cell(value_214)
                value_216 = local_t2p_l233_e0ea624ee3_200
                value_217 = _Cell(value_216)
                value_218 = local_t2p_l234_99f8724dff_207
                value_219 = _Cell(value_218)
                def value_220(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_221 = capture0._value if not capture0._state else capture0.get()
                        value_222 = _Cell(value_221)
                        value_223 = capture1._value if not capture1._state else capture1.get()
                        value_224 = _storage._copy_e18b50ad06c684(value_223, True)
                        value_225 = _Cell(value_224)
                        value_226 = capture2._value if not capture2._state else capture2.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture3._value if not capture3._state else capture3.get()
                        value_229 = _Cell(value_228)
                        return value_220(value_222, value_225, value_227, value_229)
                    return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959), (state, capture0, capture1, capture2, capture3,))
                value_230 = value_220(value_213, value_215, value_217, value_219)
                value_231 = fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, value_209, value_210, value_211, value_230, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_232 = local_t2p_l232_30d45adcf1_185
                value_233 = value_232 + 1.0
                local_t2p_l232_30d45adcf1_185 = value_233
            except _Continue:
                continue
            except _Break:
                break
        value_234 = local_t2p_l223_5ab93ccfa9_104
        value_235 = _Cell(value_234)
        value_236 = local_t2p_l224_cf6aece5de_108
        value_237 = _Cell(value_236)
        def value_238(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_239 = capture0._value if not capture0._state else capture0.get()
                value_240 = _storage._copy_e18b50ad06c684(value_239, True)
                value_241 = _Cell(value_240)
                value_242 = capture1._value if not capture1._state else capture1.get()
                value_243 = _storage._copy_e18b50ad06c684(value_242, True)
                value_244 = _Cell(value_243)
                return value_238(value_241, value_244)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673), (state, capture0, capture1,))
        value_245 = value_238(value_235, value_237)
        value_246 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getSelection", 0.0, "function getSelection() { [native code] }", False, True, value_245, True)
        local_t2p_l235_26c22d455c_246 = value_246
        value_248 = local_t2p_l204_5d2babe075_0
        value_249 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_248, "Document", True, True)
        value_250 = local_t2p_l204_5d2babe075_0
        value_251 = _Cell(value_250)
        value_252 = local_t2p_l223_5ab93ccfa9_104
        value_253 = _Cell(value_252)
        def value_254(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_255 = capture0._value if not capture0._state else capture0.get()
                value_256 = _Cell(value_255)
                value_257 = capture1._value if not capture1._state else capture1.get()
                value_258 = _storage._copy_e18b50ad06c684(value_257, True)
                value_259 = _Cell(value_258)
                return value_254(value_256, value_259)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a), (state, capture0, capture1,))
        value_260 = value_254(value_251, value_253)
        value_261 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_249, "Document.prototype", "getSelection", "value", value_260, True)
        local_t2p_l236_fe30b3e5b5_261 = 0.0
        while True:
            value_263 = local_t2p_l236_fe30b3e5b5_261
            value_264 = local_t2p_l224_cf6aece5de_108
            if value_264.tag != 7:
                raise PortableFault(1, None)
            value_265 = (value_264._payload[0] if type(value_264._payload) is tuple else value_264._payload[0].get())
            if value_265 is None:
                raise PortableFault(1, None)
            value_266 = value_265._value if not value_265._state else value_265.get()
            value_267 = (value_266._fields[3].get() if value_266._addressed & (1 << 3) else value_266._fields[3])
            if value_267 is None:
                raise PortableFault(1, None)
            value_268 = value_267._value if not value_267._state else value_267.get()
            value_269 = len(value_268.cells)
            value_270 = int(value_269) & ((1 << 64) - 1)
            value_271 = float(value_270)
            value_272 = value_263 < value_271
            value_273 = value_272
            if not value_273:
                break
            try:
                value_274 = local_t2p_l224_cf6aece5de_108
                if value_274.tag != 7:
                    raise PortableFault(1, None)
                value_275 = (value_274._payload[0] if type(value_274._payload) is tuple else value_274._payload[0].get())
                if value_275 is None:
                    raise PortableFault(1, None)
                value_276 = value_275._value if not value_275._state else value_275.get()
                value_277 = (value_276._fields[3].get() if value_276._addressed & (1 << 3) else value_276._fields[3])
                if value_277 is None:
                    raise PortableFault(1, None)
                value_278 = value_277._value if not value_277._state else value_277.get()
                value_279 = local_t2p_l236_fe30b3e5b5_261
                value_280 = value_279
                if math.isnan(value_280):
                    value_280 = 0
                elif math.isinf(value_280):
                    value_280 = ((1 << 64) - 1) if value_280 > 0 else 0
                else:
                    value_280 = int(value_280)
                value_281 = int(value_280) & ((1 << 64) - 1)
                if value_281 < 0 or value_281 >= len(value_278.cells):
                    raise PortableFault(1, None)
                value_282 = value_278.cells[value_281]
                value_282 = value_282._value if not value_282._state else value_282.get()
                local_t2p_l237_c486ecb3d7_282 = value_282
                value_284 = local_t2p_l237_c486ecb3d7_282
                if value_284 is None:
                    raise PortableFault(1, None)
                value_285 = value_284._value if not value_284._state else value_284.get()
                value_286 = (value_285._fields[0].get() if value_285._addressed & (1 << 0) else value_285._fields[0])
                value_287 = value_286.tag
                value_288 = value_287 == 4
                value_289 = value_288
                if value_288:
                    value_290 = local_t2p_l237_c486ecb3d7_282
                    if value_290 is None:
                        raise PortableFault(1, None)
                    value_291 = value_290._value if not value_290._state else value_290.get()
                    value_292 = (value_291._fields[0].get() if value_291._addressed & (1 << 0) else value_291._fields[0])
                    if value_292.tag != 4:
                        raise PortableFault(1, None)
                    value_293 = (value_292._payload[0] if type(value_292._payload) is tuple else value_292._payload[0].get())
                    value_294 = value_293 == "getSelection"
                    value_289 = value_294
                if value_289:
                    value_295 = None
                    try:
                        value_297 = local_t2p_l237_c486ecb3d7_282
                        if value_297 is None:
                            raise PortableFault(1, None)
                        value_298 = value_297._value if not value_297._state else value_297.get()
                        value_296 = value_298
                    except PortableFault as value_299:
                        value_295 = value_299
                        value_296 = None
                    value_300 = local_t2p_l235_26c22d455c_246
                    if value_295 is not None:
                        raise value_295
                    value_296._cell(1).value = value_300
                    value_301 = None
                    try:
                        value_303 = local_t2p_l237_c486ecb3d7_282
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
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_306 = local_t2p_l236_fe30b3e5b5_261
                value_307 = value_306 + 1.0
                local_t2p_l236_fe30b3e5b5_261 = value_307
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_jsBrowserTake_d682e2d5a5(state, local_t2p_l238_82cc8a8f4f_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserTake_d682e2d5a5"
    if not _by_value:
        local_t2p_l238_82cc8a8f4f_0 = local_t2p_l238_82cc8a8f4f_0._value if not local_t2p_l238_82cc8a8f4f_0._state else local_t2p_l238_82cc8a8f4f_0.get()
    try:
        value_2 = local_t2p_l238_82cc8a8f4f_0
        value_3 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_2, True)
        local_t2p_l239_4a1fc9c484_3 = value_3
        value_5 = local_t2p_l239_4a1fc9c484_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
        value_8 = not (value_7)
        if value_8:
            return False
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l239_4a1fc9c484_3
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        if value_9 is not None:
            raise value_9
        value_10._cell(6).value = False
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_jsBrowserStat_b382cbd6eb(state, local_t2p_l240_b2de68daa3_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserStat_b382cbd6eb"
    if not _by_value:
        local_t2p_l240_b2de68daa3_0 = local_t2p_l240_b2de68daa3_0._value if not local_t2p_l240_b2de68daa3_0._state else local_t2p_l240_b2de68daa3_0.get()
    try:
        value_2 = local_t2p_l240_b2de68daa3_0
        value_3 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_2, True)
        local_t2p_l241_ea025e53d8_3 = value_3
        value_5 = _Vector([], 0)
        local_t2p_l242_b6edf2537f_5 = _Cell(value_5)
        value_7 = local_t2p_l242_b6edf2537f_5
        value_8 = value_7
        local_t2p_l243_ca8ea9adc4_8 = value_8
        value_10 = local_t2p_l241_ea025e53d8_3
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        value_13 = value_12.tag
        value_14 = value_13 == 7
        if value_14:
            value_15 = local_t2p_l241_ea025e53d8_3
            value_16 = local_t2p_l241_ea025e53d8_3
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
            value_19 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_15, value_18, True)
            local_t2p_l244_a1c0e986e2_19 = value_19
            value_21 = local_t2p_l243_ca8ea9adc4_8
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = local_t2p_l241_ea025e53d8_3
            value_24 = local_t2p_l244_a1c0e986e2_19
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
            value_27 = local_t2p_l244_a1c0e986e2_19
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
            value_30 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_23, value_26, value_29, True, True)
            value_31 = value_22.capacity
            try:
                value_22.cells.append(_Cell(value_30))
                value_32 = len(value_22.cells)
                value_22.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                if value_22.capacity != value_31:
                    value_22.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_33 = local_t2p_l243_ca8ea9adc4_8
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
        local_t2p_l246_0cb76d6b74_1 = local_t2p_l246_0cb76d6b74_1._value if not local_t2p_l246_0cb76d6b74_1._state else local_t2p_l246_0cb76d6b74_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCopy_e4e5623314 = True
    try:
        value_3 = local_t2p_l245_2dbae27358_0
        value_4 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_3, True)
        local_t2p_l247_8ba40fafca_4 = value_4
        value_6 = local_t2p_l247_8ba40fafca_4
        value_7 = local_t2p_l246_0cb76d6b74_1
        value_8 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_6, value_7, True)
        local_t2p_l248_babe08786a_8 = value_8
        value_10 = local_t2p_l248_babe08786a_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
        value_13 = not (value_12)
        if value_13:
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Expected a 'StaticRange'.", True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l247_8ba40fafca_4
        value_16 = local_t2p_l248_babe08786a_8
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
        value_19 = local_t2p_l248_babe08786a_8
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
        value_22 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_15, value_18, value_21, True, True)
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e"
    if not _by_value:
        local_t2p_l249_fdaedc4341_0 = local_t2p_l249_fdaedc4341_0._value if not local_t2p_l249_fdaedc4341_0._state else local_t2p_l249_fdaedc4341_0.get()
        local_t2p_l250_56655f14ae_1 = local_t2p_l250_56655f14ae_1._value if not local_t2p_l250_56655f14ae_1._state else local_t2p_l250_56655f14ae_1.get()
    try:
        value_3 = local_t2p_l250_56655f14ae_1
        value_4 = value_3 < 0.0
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l249_fdaedc4341_0
        value_6 = local_t2p_l250_56655f14ae_1
        value_7 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_5, value_6, True)
        local_t2p_l251_ee109d0e5e_7 = value_7
        value_9 = local_t2p_l251_ee109d0e5e_7
        value_10 = value_9 == "true"
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l251_ee109d0e5e_7
            value_13 = value_12 == "plaintext-only"
            value_11 = value_13
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea = False
def fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea"
    if not _by_value:
        local_t2p_l252_8ef0626be3_0 = local_t2p_l252_8ef0626be3_0._value if not local_t2p_l252_8ef0626be3_0._state else local_t2p_l252_8ef0626be3_0.get()
        local_t2p_l253_976a7ba71d_1 = local_t2p_l253_976a7ba71d_1._value if not local_t2p_l253_976a7ba71d_1._state else local_t2p_l253_976a7ba71d_1.get()
        local_t2p_l254_9eb1c5a67d_2 = local_t2p_l254_9eb1c5a67d_2._value if not local_t2p_l254_9eb1c5a67d_2._state else local_t2p_l254_9eb1c5a67d_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea = True
    try:
        value_4 = local_t2p_l254_9eb1c5a67d_2
        local_t2p_l255_f3b5395029_4 = value_4
        while True:
            value_6 = local_t2p_l255_f3b5395029_4
            value_7 = value_6 >= 0.0
            value_8 = value_7
            if not value_8:
                break
            try:
                value_9 = local_t2p_l255_f3b5395029_4
                value_10 = local_t2p_l253_976a7ba71d_1
                value_11 = value_9 == value_10
                if value_11:
                    return True
                else:
                    pass
                value_12 = local_t2p_l252_8ef0626be3_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = local_t2p_l255_f3b5395029_4
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_15, True)
                local_t2p_l256_f6bd75e590_16 = value_16
                value_18 = local_t2p_l256_f6bd75e590_16
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = value_20 != ""
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l252_8ef0626be3_0
                    value_24 = local_t2p_l255_f3b5395029_4
                    value_25 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_23, value_24, True)
                    value_26 = value_25 == "false"
                    value_22 = value_26
                if value_22:
                    return False
                else:
                    pass
                value_27 = local_t2p_l256_f6bd75e590_16
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                local_t2p_l255_f3b5395029_4 = value_29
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

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8 = False
def fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8"
    if not _by_value:
        local_t2p_l257_5f50f1db47_0 = local_t2p_l257_5f50f1db47_0._value if not local_t2p_l257_5f50f1db47_0._state else local_t2p_l257_5f50f1db47_0.get()
        local_t2p_l258_e93f55970c_1 = local_t2p_l258_e93f55970c_1._value if not local_t2p_l258_e93f55970c_1._state else local_t2p_l258_e93f55970c_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserCare_83f14ec0c8 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l259_a965fa378c_3 = _Cell(value_3)
        value_5 = local_t2p_l259_a965fa378c_3
        value_6 = value_5
        local_t2p_l260_14554628c3_6 = value_6
        value_8 = local_t2p_l257_5f50f1db47_0
        value_9 = local_t2p_l258_e93f55970c_1
        value_10 = fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_8, value_9, True)
        value_11 = not (value_10)
        if value_11:
            value_12 = local_t2p_l260_14554628c3_6
            return value_12
        else:
            pass
        value_13 = local_t2p_l257_5f50f1db47_0
        value_14 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_13, True)
        local_t2p_l261_2cf8e99793_14 = value_14
        value_16 = local_t2p_l261_2cf8e99793_14
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
        value_19 = value_18.tag
        value_20 = value_19 != 7
        if value_20:
            value_21 = local_t2p_l260_14554628c3_6
            return value_21
        else:
            pass
        value_22 = local_t2p_l261_2cf8e99793_14
        value_23 = local_t2p_l261_2cf8e99793_14
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
        value_26 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_22, value_25, True)
        local_t2p_l262_1a84a42345_26 = value_26
        value_28 = local_t2p_l262_1a84a42345_26
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
        value_31 = local_t2p_l262_1a84a42345_26
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
        value_34 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_30, value_33, True)
        value_35 = not (value_34)
        value_36 = value_35
        if not value_35:
            value_37 = local_t2p_l257_5f50f1db47_0
            value_38 = local_t2p_l258_e93f55970c_1
            value_39 = local_t2p_l262_1a84a42345_26
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
            value_44 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_37, value_38, value_43, True)
            value_45 = not (value_44)
            value_36 = value_45
        if value_36:
            value_46 = local_t2p_l260_14554628c3_6
            return value_46
        else:
            pass
        value_47 = local_t2p_l257_5f50f1db47_0
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
        value_50 = local_t2p_l262_1a84a42345_26
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
        value_55 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_49, value_54, True)
        local_t2p_l263_8a9df07565_55 = value_55
        value_57 = local_t2p_l263_8a9df07565_55
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
        value_60 = value_59 != "#text"
        value_61 = value_60
        if value_60:
            value_62 = local_t2p_l263_8a9df07565_55
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
            value_65 = value_64 == ""
            value_61 = value_65
        if value_61:
            value_66 = local_t2p_l260_14554628c3_6
            return value_66
        else:
            pass
        value_67 = local_t2p_l262_1a84a42345_26
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
        if value_69 is None:
            raise PortableFault(1, None)
        value_70 = value_69._value if not value_69._state else value_69.get()
        value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
        value_72 = value_71 < 0.0
        value_73 = value_72
        if not value_72:
            value_74 = local_t2p_l262_1a84a42345_26
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
            value_79 = local_t2p_l257_5f50f1db47_0
            value_80 = local_t2p_l263_8a9df07565_55
            if value_80 is None:
                raise PortableFault(1, None)
            value_81 = value_80._value if not value_80._state else value_80.get()
            value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
            value_83 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_79, value_82, True)
            value_84 = value_78 > value_83
            value_73 = value_84
        if value_73:
            value_85 = local_t2p_l260_14554628c3_6
            return value_85
        else:
            pass
        value_86 = local_t2p_l260_14554628c3_6
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = local_t2p_l263_8a9df07565_55
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
        value_91 = value_87.capacity
        try:
            value_87.cells.append(_Cell(value_90))
            value_92 = len(value_87.cells)
            value_87.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
            if value_87.capacity != value_91:
                value_87.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_93 = local_t2p_l260_14554628c3_6
        if value_93 is None:
            raise PortableFault(1, None)
        value_94 = value_93._value if not value_93._state else value_93.get()
        value_95 = local_t2p_l262_1a84a42345_26
        if value_95 is None:
            raise PortableFault(1, None)
        value_96 = value_95._value if not value_95._state else value_95.get()
        value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
        if value_97 is None:
            raise PortableFault(1, None)
        value_98 = value_97._value if not value_97._state else value_97.get()
        value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
        value_100 = value_94.capacity
        try:
            value_94.cells.append(_Cell(value_99))
            value_101 = len(value_94.cells)
            value_94.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
            if value_94.capacity != value_100:
                value_94.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_102 = local_t2p_l260_14554628c3_6
        return value_102
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEnsu_cc9314c58d"
    if not _by_value:
        local_t2p_l264_f5e4a8caf5_0 = local_t2p_l264_f5e4a8caf5_0._value if not local_t2p_l264_f5e4a8caf5_0._state else local_t2p_l264_f5e4a8caf5_0.get()
        local_t2p_l265_b22032509d_1 = local_t2p_l265_b22032509d_1._value if not local_t2p_l265_b22032509d_1._state else local_t2p_l265_b22032509d_1.get()
    try:
        value_3 = local_t2p_l264_f5e4a8caf5_0
        value_4 = local_t2p_l265_b22032509d_1
        value_5 = fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_3, value_4, True)
        value_6 = not (value_5)
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l264_f5e4a8caf5_0
        value_8 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_7, True)
        local_t2p_l266_fee92970db_8 = value_8
        value_10 = local_t2p_l266_fee92970db_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        value_13 = value_12.tag
        value_14 = value_13 == 7
        if value_14:
            value_15 = local_t2p_l266_fee92970db_8
            value_16 = local_t2p_l266_fee92970db_8
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
            value_19 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_15, value_18, True)
            local_t2p_l267_652bd99482_19 = value_19
            value_21 = local_t2p_l264_f5e4a8caf5_0
            value_22 = local_t2p_l265_b22032509d_1
            value_23 = local_t2p_l267_652bd99482_19
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
            value_28 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_21, value_22, value_27, True)
            value_29 = value_28
            if value_28:
                value_30 = local_t2p_l264_f5e4a8caf5_0
                value_31 = local_t2p_l265_b22032509d_1
                value_32 = local_t2p_l267_652bd99482_19
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                value_37 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_30, value_31, value_36, True)
                value_29 = value_37
            if value_29:
                return None
            else:
                pass
        else:
            pass
        value_38 = local_t2p_l265_b22032509d_1
        value_39 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_38, 0.0)
        local_t2p_l268_7121389634_39 = _Cell(value_39)
        value_41 = local_t2p_l268_7121389634_39
        value_42 = value_41
        local_t2p_l269_2fffba3d24_42 = value_42
        value_44 = local_t2p_l266_fee92970db_8
        value_45 = local_t2p_l269_2fffba3d24_42
        value_46 = local_t2p_l269_2fffba3d24_42
        value_47 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_44, value_45, value_46, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c = False
def fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, local_t2p_l273_599ca134c8_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c"
    if not _by_value:
        local_t2p_l270_e75ef8568a_0 = local_t2p_l270_e75ef8568a_0._value if not local_t2p_l270_e75ef8568a_0._state else local_t2p_l270_e75ef8568a_0.get()
        local_t2p_l271_bf8de92c10_1 = local_t2p_l271_bf8de92c10_1._value if not local_t2p_l271_bf8de92c10_1._state else local_t2p_l271_bf8de92c10_1.get()
        local_t2p_l272_de3e04135b_2 = local_t2p_l272_de3e04135b_2._value if not local_t2p_l272_de3e04135b_2._state else local_t2p_l272_de3e04135b_2.get()
        local_t2p_l273_599ca134c8_3 = local_t2p_l273_599ca134c8_3._value if not local_t2p_l273_599ca134c8_3._state else local_t2p_l273_599ca134c8_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c, unit_557cc4ea44b0, unit_978244ecfe9e, unit_aae94d9c4648, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_editable_ts_jsBrowserEdit_e53e56534c = True
    try:
        value_5 = local_t2p_l270_e75ef8568a_0
        value_6 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_5, True)
        local_t2p_l274_814c01004e_6 = value_6
        value_8 = local_t2p_l270_e75ef8568a_0
        value_9 = local_t2p_l271_bf8de92c10_1
        value_10 = fn_t2p_rt_browser_editable_ts_jsBrowserEdit_48d5d6608e(state, value_8, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l274_814c01004e_6
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
            value_16 = value_15.tag
            value_17 = value_16 != 7
            value_12 = value_17
        if value_12:
            raise _Return(False)
        else:
            pass
        value_18 = local_t2p_l274_814c01004e_6
        value_19 = local_t2p_l274_814c01004e_6
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
        value_22 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_18, value_21, True)
        local_t2p_l275_13f950b6f8_22 = value_22
        value_24 = local_t2p_l275_13f950b6f8_22
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
        local_t2p_l276_55f02fefb6_26 = value_26
        value_28 = local_t2p_l275_13f950b6f8_22
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
        local_t2p_l277_0aa4415d08_30 = value_30
        value_32 = local_t2p_l270_e75ef8568a_0
        value_33 = local_t2p_l271_bf8de92c10_1
        value_34 = local_t2p_l276_55f02fefb6_26
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
        value_37 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_32, value_33, value_36, True)
        value_38 = not (value_37)
        value_39 = value_38
        if not value_38:
            value_40 = local_t2p_l270_e75ef8568a_0
            value_41 = local_t2p_l271_bf8de92c10_1
            value_42 = local_t2p_l277_0aa4415d08_30
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
            value_45 = fn_t2p_rt_browser_editable_ts_inside_23499__ad7aa983ea(state, value_40, value_41, value_44, True)
            value_46 = not (value_45)
            value_39 = value_46
        if value_39:
            raise _Return(False)
        else:
            pass
        value_47 = local_t2p_l276_55f02fefb6_26
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
        value_50 = local_t2p_l277_0aa4415d08_30
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
        value_53 = value_49 != value_52
        if value_53:
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: editing across text containers requires range deletion", True)
            raise _Return(False)
        else:
            pass
        value_55 = local_t2p_l270_e75ef8568a_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        value_58 = local_t2p_l276_55f02fefb6_26
        if value_58 is None:
            raise PortableFault(1, None)
        value_59 = value_58._value if not value_58._state else value_58.get()
        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
        value_61 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_57, value_60, True)
        local_t2p_l278_ed361bf816_61 = value_61
        value_63 = local_t2p_l278_ed361bf816_61
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
        local_t2p_l279_6d31a1df08_65 = value_65
        value_67 = local_t2p_l276_55f02fefb6_26
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
        local_t2p_l280_ccb2842d97_69 = value_69
        value_71 = local_t2p_l272_de3e04135b_2
        value_72 = value_71 != "insertText"
        value_73 = value_72
        if value_72:
            value_74 = local_t2p_l272_de3e04135b_2
            value_75 = value_74 != "deleteContentBackward"
            value_73 = value_75
        if value_73:
            value_76 = local_t2p_l272_de3e04135b_2
            value_77 = "t2p: unhandled default editing operation " + value_76
            value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_77, True)
            raise _Return(False)
        else:
            pass
        value_79 = local_t2p_l278_ed361bf816_61
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
        value_82 = value_81 == "#text"
        if value_82:
            value_83 = local_t2p_l278_ed361bf816_61
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
            value_86 = value_85.encode('utf-16-le')
            def value_87(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_88 = value_87(value_86)
            local_t2p_l281_864fd093f5_88 = _Cell(value_88)
            value_90 = local_t2p_l281_864fd093f5_88
            value_91 = value_90
            local_t2p_l282_eccd916f33_91 = value_91
            value_93 = local_t2p_l272_de3e04135b_2
            value_94 = value_93 == "deleteContentBackward"
            value_95 = value_94
            if value_94:
                value_96 = local_t2p_l280_ccb2842d97_69
                value_97 = local_t2p_l277_0aa4415d08_30
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97._value if not value_97._state else value_97.get()
                value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                value_100 = value_96 == value_99
                value_95 = value_100
            if value_95:
                value_101 = local_t2p_l280_ccb2842d97_69
                value_102 = value_101 == 0.0
                if value_102:
                    def value_103():
                        nonlocal local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, local_t2p_l273_599ca134c8_3, local_t2p_l279_6d31a1df08_65, local_t2p_l280_ccb2842d97_69
                        raise _Return(False)
                    value_103()
                else:
                    pass
                value_104 = local_t2p_l280_ccb2842d97_69
                value_105 = value_104 - 1.0
                local_t2p_l280_ccb2842d97_69 = value_105
                value_106 = local_t2p_l280_ccb2842d97_69
                value_107 = value_106 > 0.0
                value_108 = value_107
                if value_107:
                    value_109 = local_t2p_l282_eccd916f33_91
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109._value if not value_109._state else value_109.get()
                    value_111 = local_t2p_l280_ccb2842d97_69
                    value_112 = value_111
                    if math.isnan(value_112):
                        value_112 = 0
                    elif math.isinf(value_112):
                        value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                    else:
                        value_112 = int(value_112)
                    value_113 = int(value_112) & ((1 << 64) - 1)
                    if value_113 < 0 or value_113 >= len(value_110.cells):
                        raise PortableFault(1, None)
                    value_114 = value_110.cells[value_113]
                    value_114 = value_114._value if not value_114._state else value_114.get()
                    value_115 = value_114 >= 56320.0
                    value_108 = value_115
                value_116 = value_108
                if value_108:
                    value_117 = local_t2p_l282_eccd916f33_91
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = local_t2p_l280_ccb2842d97_69
                    value_120 = value_119
                    if math.isnan(value_120):
                        value_120 = 0
                    elif math.isinf(value_120):
                        value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                    else:
                        value_120 = int(value_120)
                    value_121 = int(value_120) & ((1 << 64) - 1)
                    if value_121 < 0 or value_121 >= len(value_118.cells):
                        raise PortableFault(1, None)
                    value_122 = value_118.cells[value_121]
                    value_122 = value_122._value if not value_122._state else value_122.get()
                    value_123 = value_122 <= 57343.0
                    value_116 = value_123
                value_124 = value_116
                if value_116:
                    value_125 = local_t2p_l282_eccd916f33_91
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125._value if not value_125._state else value_125.get()
                    value_127 = local_t2p_l280_ccb2842d97_69
                    value_128 = value_127 - 1.0
                    value_129 = value_128
                    if math.isnan(value_129):
                        value_129 = 0
                    elif math.isinf(value_129):
                        value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                    else:
                        value_129 = int(value_129)
                    value_130 = int(value_129) & ((1 << 64) - 1)
                    if value_130 < 0 or value_130 >= len(value_126.cells):
                        raise PortableFault(1, None)
                    value_131 = value_126.cells[value_130]
                    value_131 = value_131._value if not value_131._state else value_131.get()
                    value_132 = value_131 >= 55296.0
                    value_124 = value_132
                value_133 = value_124
                if value_124:
                    value_134 = local_t2p_l282_eccd916f33_91
                    if value_134 is None:
                        raise PortableFault(1, None)
                    value_135 = value_134._value if not value_134._state else value_134.get()
                    value_136 = local_t2p_l280_ccb2842d97_69
                    value_137 = value_136 - 1.0
                    value_138 = value_137
                    if math.isnan(value_138):
                        value_138 = 0
                    elif math.isinf(value_138):
                        value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                    else:
                        value_138 = int(value_138)
                    value_139 = int(value_138) & ((1 << 64) - 1)
                    if value_139 < 0 or value_139 >= len(value_135.cells):
                        raise PortableFault(1, None)
                    value_140 = value_135.cells[value_139]
                    value_140 = value_140._value if not value_140._state else value_140.get()
                    value_141 = value_140 <= 56319.0
                    value_133 = value_141
                if value_133:
                    def value_142():
                        nonlocal local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, local_t2p_l273_599ca134c8_3, local_t2p_l279_6d31a1df08_65, local_t2p_l280_ccb2842d97_69
                        value_143 = local_t2p_l280_ccb2842d97_69
                        value_144 = value_143 - 1.0
                        local_t2p_l280_ccb2842d97_69 = value_144
                    value_142()
                else:
                    pass
            else:
                pass
            value_145 = local_t2p_l270_e75ef8568a_0
            if value_145 is None:
                raise PortableFault(1, None)
            value_146 = value_145._value if not value_145._state else value_145.get()
            value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
            value_148 = local_t2p_l279_6d31a1df08_65
            value_149 = local_t2p_l282_eccd916f33_91
            if value_149 is None:
                raise PortableFault(1, None)
            value_150 = value_149._value if not value_149._state else value_149.get()
            value_151 = 0.0
            if math.isnan(value_151):
                value_151 = 0
            elif math.isinf(value_151):
                value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
            else:
                value_151 = int(value_151)
            value_152 = int(value_151) & ((1 << 64) - 1)
            value_153 = local_t2p_l280_ccb2842d97_69
            value_154 = value_153
            if math.isnan(value_154):
                value_154 = 0
            elif math.isinf(value_154):
                value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
            else:
                value_154 = int(value_154)
            value_155 = int(value_154) & ((1 << 64) - 1)
            if value_152 < 0 or value_155 < value_152 or value_155 > len(value_150.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_156 = bytearray()
            for value_157 in range(value_152, value_155):
                value_158 = value_150.cells[value_157]
                value_158 = value_158._value if not value_158._state else value_158.get()
                if not (0 <= value_158 <= 65535) or int(value_158) != value_158:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_159 = int(value_158)
                value_156.append(value_159 & 255)
                value_156.append(value_159 >> 8)
            try:
                value_160 = value_156.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_161 = local_t2p_l273_599ca134c8_3
            value_162 = value_160 + value_161
            value_163 = local_t2p_l282_eccd916f33_91
            if value_163 is None:
                raise PortableFault(1, None)
            value_164 = value_163._value if not value_163._state else value_163.get()
            value_165 = local_t2p_l277_0aa4415d08_30
            if value_165 is None:
                raise PortableFault(1, None)
            value_166 = value_165._value if not value_165._state else value_165.get()
            value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
            value_168 = value_167
            if math.isnan(value_168):
                value_168 = 0
            elif math.isinf(value_168):
                value_168 = ((1 << 64) - 1) if value_168 > 0 else 0
            else:
                value_168 = int(value_168)
            value_169 = int(value_168) & ((1 << 64) - 1)
            value_170 = local_t2p_l282_eccd916f33_91
            if value_170 is None:
                raise PortableFault(1, None)
            value_171 = value_170._value if not value_170._state else value_170.get()
            value_172 = len(value_171.cells)
            value_173 = int(value_172) & ((1 << 64) - 1)
            value_174 = float(value_173)
            value_175 = value_174
            if math.isnan(value_175):
                value_175 = 0
            elif math.isinf(value_175):
                value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
            else:
                value_175 = int(value_175)
            value_176 = int(value_175) & ((1 << 64) - 1)
            if value_169 < 0 or value_176 < value_169 or value_176 > len(value_164.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_177 = bytearray()
            for value_178 in range(value_169, value_176):
                value_179 = value_164.cells[value_178]
                value_179 = value_179._value if not value_179._state else value_179.get()
                if not (0 <= value_179 <= 65535) or int(value_179) != value_179:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_180 = int(value_179)
                value_177.append(value_180 & 255)
                value_177.append(value_180 >> 8)
            try:
                value_181 = value_177.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_182 = value_162 + value_181
            value_183 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de(state, value_147, value_148, value_182, True)
        else:
            value_184 = local_t2p_l276_55f02fefb6_26
            if value_184 is None:
                raise PortableFault(1, None)
            value_185 = value_184._value if not value_184._state else value_184.get()
            value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
            value_187 = local_t2p_l277_0aa4415d08_30
            if value_187 is None:
                raise PortableFault(1, None)
            value_188 = value_187._value if not value_187._state else value_187.get()
            value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
            value_190 = value_186 != value_189
            if value_190:
                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: default child selection replacement requires its range owner", True)
                raise _Return(False)
            else:
                pass
            value_192 = local_t2p_l272_de3e04135b_2
            value_193 = value_192 == "deleteContentBackward"
            if value_193:
                raise _Return(False)
            else:
                pass
            value_194 = local_t2p_l270_e75ef8568a_0
            if value_194 is None:
                raise PortableFault(1, None)
            value_195 = value_194._value if not value_194._state else value_194.get()
            value_196 = (value_195._fields[0].get() if value_195._addressed & (1 << 0) else value_195._fields[0])
            value_197 = local_t2p_l273_599ca134c8_3
            value_198 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_196, value_197, True)
            local_t2p_l279_6d31a1df08_65 = value_198
            value_199 = local_t2p_l280_ccb2842d97_69
            value_200 = local_t2p_l278_ed361bf816_61
            if value_200 is None:
                raise PortableFault(1, None)
            value_201 = value_200._value if not value_200._state else value_200.get()
            value_202 = (value_201._fields[6].get() if value_201._addressed & (1 << 6) else value_201._fields[6])
            if value_202 is None:
                raise PortableFault(1, None)
            value_203 = value_202._value if not value_202._state else value_202.get()
            value_204 = len(value_203.cells)
            value_205 = int(value_204) & ((1 << 64) - 1)
            value_206 = float(value_205)
            value_207 = value_199 == value_206
            if value_207:
                value_209 = -(1.0)
                value_208 = value_209
            else:
                value_210 = local_t2p_l278_ed361bf816_61
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210._value if not value_210._state else value_210.get()
                value_212 = (value_211._fields[6].get() if value_211._addressed & (1 << 6) else value_211._fields[6])
                if value_212 is None:
                    raise PortableFault(1, None)
                value_213 = value_212._value if not value_212._state else value_212.get()
                value_214 = local_t2p_l280_ccb2842d97_69
                value_215 = value_214
                if math.isnan(value_215):
                    value_215 = 0
                elif math.isinf(value_215):
                    value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                else:
                    value_215 = int(value_215)
                value_216 = int(value_215) & ((1 << 64) - 1)
                if value_216 < 0 or value_216 >= len(value_213.cells):
                    raise PortableFault(1, None)
                value_217 = value_213.cells[value_216]
                value_217 = value_217._value if not value_217._state else value_217.get()
                value_208 = value_217
            local_t2p_l283_a60f7df81f_217 = value_208
            value_219 = local_t2p_l270_e75ef8568a_0
            if value_219 is None:
                raise PortableFault(1, None)
            value_220 = value_219._value if not value_219._state else value_219.get()
            value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
            value_222 = local_t2p_l278_ed361bf816_61
            if value_222 is None:
                raise PortableFault(1, None)
            value_223 = value_222._value if not value_222._state else value_222.get()
            value_224 = (value_223._fields[0].get() if value_223._addressed & (1 << 0) else value_223._fields[0])
            value_225 = local_t2p_l279_6d31a1df08_65
            value_226 = local_t2p_l283_a60f7df81f_217
            value_227 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, value_221, value_224, value_225, value_226, True)
            local_t2p_l284_dfa7d30a39_227 = value_227
            value_229 = local_t2p_l284_dfa7d30a39_227
            value_230 = value_229 != ""
            if value_230:
                value_231 = local_t2p_l270_e75ef8568a_0
                value_232 = local_t2p_l284_dfa7d30a39_227
                value_233 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_231, value_232, "Text insertion failed.", True)
                raise _Thrown("_exception_e18b50ad06c684", value_233, True)
            else:
                pass
            local_t2p_l280_ccb2842d97_69 = 0.0
        value_234 = local_t2p_l279_6d31a1df08_65
        value_235 = local_t2p_l280_ccb2842d97_69
        value_236 = local_t2p_l273_599ca134c8_3
        value_237 = len(value_236.encode('utf-16-le')) // 2
        value_238 = int(value_237) & ((1 << 64) - 1)
        value_239 = float(value_238)
        value_240 = value_235 + value_239
        value_241 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_234, value_240)
        local_t2p_l285_2425caa580_241 = _Cell(value_241)
        value_243 = local_t2p_l285_2425caa580_241
        value_244 = value_243
        local_t2p_l286_8dc26dbca8_244 = value_244
        value_246 = local_t2p_l274_814c01004e_6
        value_247 = local_t2p_l286_8dc26dbca8_244
        value_248 = local_t2p_l286_8dc26dbca8_244
        value_249 = fn_t2p_rt_browser_editable_ts_assigned_1495_209199ae91(state, value_246, value_247, value_248, False, True)
        raise _Return(True)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_jsBrowserRang_a3945ee1cc(state, local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_jsBrowserRang_a3945ee1cc"
    if not _by_value:
        local_t2p_l287_01dde00aec_0 = local_t2p_l287_01dde00aec_0._value if not local_t2p_l287_01dde00aec_0._state else local_t2p_l287_01dde00aec_0.get()
        local_t2p_l288_8122bdc4d3_1 = local_t2p_l288_8122bdc4d3_1._value if not local_t2p_l288_8122bdc4d3_1._state else local_t2p_l288_8122bdc4d3_1.get()
    try:
        value_3 = local_t2p_l287_01dde00aec_0
        value_4 = fn_t2p_rt_browser_editable_ts_stateOf_4341__0ef7d24cc7(state, value_3, True)
        local_t2p_l289_4cb4af9464_4 = value_4
        value_6 = local_t2p_l289_4cb4af9464_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = local_t2p_l287_01dde00aec_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l288_8122bdc4d3_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l289_4cb4af9464_4
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = value_18.clone() if value_18 is not None else None
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_15(value_17, value_20, value_22)
            return _Function(fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a, invoke, clone, state._function_code(fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a), (state, capture0, capture1, capture2,))
        value_23 = value_15(value_10, value_12, value_14)
        value_24 = fn_t2p_rt_browser_editable_ts_method_9674___e48cd7fcb9(state, value_8, "getBoundingClientRect", 0.0, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d"
    if not _by_value:
        local_t2p_l290_3751000242_0 = local_t2p_l290_3751000242_0._value if not local_t2p_l290_3751000242_0._state else local_t2p_l290_3751000242_0.get()
        local_t2p_l291_5809a249c8_1 = local_t2p_l291_5809a249c8_1._value if not local_t2p_l291_5809a249c8_1._state else local_t2p_l291_5809a249c8_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_55f785966d = True
    try:
        value_4 = local_t2p_l290_3751000242_0
        value_5 = local_t2p_l290_3751000242_0
        value_6 = local_t2p_l291_5809a249c8_1
        value_7 = fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, value_5, value_6, True)
        value_8 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_4, value_7, True)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e"
    if not _by_value:
        local_t2p_l293_f687b2b006_0 = local_t2p_l293_f687b2b006_0._value if not local_t2p_l293_f687b2b006_0._state else local_t2p_l293_f687b2b006_0.get()
        local_t2p_l294_45012bf809_1 = local_t2p_l294_45012bf809_1._value if not local_t2p_l294_45012bf809_1._state else local_t2p_l294_45012bf809_1.get()
        local_t2p_l295_2000fa4f39_2 = local_t2p_l295_2000fa4f39_2._value if not local_t2p_l295_2000fa4f39_2._state else local_t2p_l295_2000fa4f39_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40, unit_d4a918f8e741, unit_eb89fb697373, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_7739db411e = True
    try:
        value_4 = local_t2p_l293_f687b2b006_0
        value_5 = local_t2p_l294_45012bf809_1
        value_6 = fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, value_4, value_5, True)
        local_t2p_l296_e9b6d1fa5b_6 = value_6
        local_t2p_l297_2848b409cc_7 = "Failed to set the 'contentEditable' property on 'HTMLElement': "
        value_9 = local_t2p_l295_2000fa4f39_2
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: direct contentEditable setter needs its missing-argument protocol", True)
            raise _Return(value_15)
        else:
            pass
        value_16 = local_t2p_l295_2000fa4f39_2
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = 0.0
        if math.isnan(value_18):
            value_18 = 0
        elif math.isinf(value_18):
            value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
        else:
            value_18 = int(value_18)
        value_19 = int(value_18) & ((1 << 64) - 1)
        if value_19 < 0 or value_19 >= len(value_17.cells):
            raise PortableFault(1, None)
        value_20 = value_17.cells[value_19]
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l297_2848b409cc_7
        value_22 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_20, value_21, True)
        local_t2p_l298_485020c907_22 = value_22
        value_24 = local_t2p_l298_485020c907_22
        value_25 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_24, True)
        local_t2p_l299_75376850f1_25 = value_25
        value_27 = local_t2p_l299_75376850f1_25
        value_28 = value_27 == "inherit"
        if value_28:
            value_29 = local_t2p_l293_f687b2b006_0
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
            value_32 = local_t2p_l296_e9b6d1fa5b_6
            value_33 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_2662ba516c(state, value_31, value_32, "contenteditable", True)
        else:
            value_34 = local_t2p_l299_75376850f1_25
            value_35 = value_34 == "true"
            value_36 = value_35
            if not value_35:
                value_37 = local_t2p_l299_75376850f1_25
                value_38 = value_37 == "false"
                value_36 = value_38
            value_39 = value_36
            if not value_36:
                value_40 = local_t2p_l299_75376850f1_25
                value_41 = value_40 == "plaintext-only"
                value_39 = value_41
            if value_39:
                value_42 = local_t2p_l293_f687b2b006_0
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                value_45 = local_t2p_l296_e9b6d1fa5b_6
                value_46 = local_t2p_l299_75376850f1_25
                value_47 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_44, value_45, "contenteditable", value_46, True)
            else:
                value_48 = local_t2p_l293_f687b2b006_0
                value_49 = local_t2p_l297_2848b409cc_7
                value_50 = value_49 + "The value provided ('"
                value_51 = local_t2p_l298_485020c907_22
                value_52 = value_50 + value_51
                value_53 = value_52 + "') is not one of 'true', 'false', 'plaintext-only', or 'inherit'."
                value_54 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_48, "SyntaxError", value_53, True)
                raise _Thrown("_exception_e18b50ad06c684", value_54, True)
        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_55)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96(state, local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, local_t2p_l302_10e8864d93_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96"
    if not _by_value:
        local_t2p_l300_5837fcac6d_0 = local_t2p_l300_5837fcac6d_0._value if not local_t2p_l300_5837fcac6d_0._state else local_t2p_l300_5837fcac6d_0.get()
        local_t2p_l301_ffbfeb1fe0_1 = local_t2p_l301_ffbfeb1fe0_1._value if not local_t2p_l301_ffbfeb1fe0_1._state else local_t2p_l301_ffbfeb1fe0_1.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96, unit_bc6bfd611a40, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a2a5d51f96 = True
    try:
        value_4 = local_t2p_l300_5837fcac6d_0
        value_5 = local_t2p_l301_ffbfeb1fe0_1
        value_6 = fn_t2p_rt_browser_editable_ts_index_1054____5590998590(state, value_4, value_5, True)
        local_t2p_l303_3e82642130_6 = value_6
        while True:
            value_8 = local_t2p_l303_3e82642130_6
            value_9 = value_8 >= 0.0
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = local_t2p_l300_5837fcac6d_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = local_t2p_l303_3e82642130_6
                value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_14, True)
                local_t2p_l304_f7bf752b09_15 = value_15
                value_17 = local_t2p_l304_f7bf752b09_15
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                value_20 = value_19 == "http://www.w3.org/1999/xhtml"
                if value_20:
                    value_21 = local_t2p_l300_5837fcac6d_0
                    value_22 = local_t2p_l303_3e82642130_6
                    value_23 = fn_t2p_rt_browser_editable_ts_value_1298____3ab74be7b7(state, value_21, value_22, True)
                    local_t2p_l305_b60955803d_23 = value_23
                    value_25 = local_t2p_l305_b60955803d_23
                    value_26 = value_25 == "true"
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l305_b60955803d_23
                        value_29 = value_28 == "plaintext-only"
                        value_27 = value_29
                    if value_27:
                        value_30 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
                        return value_30
                    else:
                        pass
                    value_31 = local_t2p_l305_b60955803d_23
                    value_32 = value_31 == "false"
                    if value_32:
                        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
                        return value_33
                    else:
                        pass
                else:
                    pass
                value_34 = local_t2p_l304_f7bf752b09_15
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                local_t2p_l303_3e82642130_6 = value_36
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
        value_37 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3, local_t2p_l310_3975a271aa_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2c3e90dd76"
    if not _by_value:
        local_t2p_l306_e215249c92_0 = local_t2p_l306_e215249c92_0._value if not local_t2p_l306_e215249c92_0._state else local_t2p_l306_e215249c92_0.get()
        local_t2p_l309_1a90556cb8_3 = local_t2p_l309_1a90556cb8_3._value if not local_t2p_l309_1a90556cb8_3._state else local_t2p_l309_1a90556cb8_3.get()
    try:
        value_6 = local_t2p_l306_e215249c92_0
        value_7 = local_t2p_l309_1a90556cb8_3
        if value_6 is None:
            raise PortableFault(1, None)
        value_8 = value_6.invoke(value_7)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de(state, local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, local_t2p_l313_f74b5ddcdd_2, local_t2p_l314_1c638b37ab_3, local_t2p_l315_124c45f2b1_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_3e86f206de"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_0 = local_t2p_l311_53ad2dc0e0_0._value if not local_t2p_l311_53ad2dc0e0_0._state else local_t2p_l311_53ad2dc0e0_0.get()
        local_t2p_l314_1c638b37ab_3 = local_t2p_l314_1c638b37ab_3._value if not local_t2p_l314_1c638b37ab_3._state else local_t2p_l314_1c638b37ab_3.get()
        local_t2p_l315_124c45f2b1_4 = local_t2p_l315_124c45f2b1_4._value if not local_t2p_l315_124c45f2b1_4._state else local_t2p_l315_124c45f2b1_4.get()
    try:
        value_6 = local_t2p_l311_53ad2dc0e0_0
        value_7 = local_t2p_l314_1c638b37ab_3
        value_8 = local_t2p_l315_124c45f2b1_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_895901716e = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3, local_t2p_l322_de35ee4485_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37"
    if not _by_value:
        local_t2p_l318_9016ab678c_0 = local_t2p_l318_9016ab678c_0._value if not local_t2p_l318_9016ab678c_0._state else local_t2p_l318_9016ab678c_0.get()
        local_t2p_l319_55f9447d0a_1 = local_t2p_l319_55f9447d0a_1._value if not local_t2p_l319_55f9447d0a_1._state else local_t2p_l319_55f9447d0a_1.get()
        local_t2p_l320_011cf9de93_2 = local_t2p_l320_011cf9de93_2._value if not local_t2p_l320_011cf9de93_2._state else local_t2p_l320_011cf9de93_2.get()
        local_t2p_l322_de35ee4485_4 = local_t2p_l322_de35ee4485_4._value if not local_t2p_l322_de35ee4485_4._state else local_t2p_l322_de35ee4485_4.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_a63f7eec37 = True
    try:
        value_6 = local_t2p_l320_011cf9de93_2
        value_7 = value_6 == "Range"
        if value_7:
            value_8 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(0.0, 0.0)
            local_t2p_l323_ed570822ba_8 = _Cell(value_8)
            value_10 = local_t2p_l323_ed570822ba_8
            value_11 = value_10
            local_t2p_l324_b4cf9a5979_11 = value_11
            value_13 = local_t2p_l318_9016ab678c_0
            value_14 = local_t2p_l324_b4cf9a5979_11
            value_15 = local_t2p_l324_b4cf9a5979_11
            value_16 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_13, value_14, value_15, False, True)
            return value_16
        else:
            pass
        value_17 = local_t2p_l320_011cf9de93_2
        value_18 = value_17 == "StaticRange"
        if value_18:
            value_19 = local_t2p_l322_de35ee4485_4
            value_20 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_19, 1.0, "Failed to construct 'StaticRange': ", True)
            value_21 = local_t2p_l322_de35ee4485_4
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = 0.0
            if math.isnan(value_23):
                value_23 = 0
            elif math.isinf(value_23):
                value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
            else:
                value_23 = int(value_23)
            value_24 = int(value_23) & ((1 << 64) - 1)
            if value_24 < 0 or value_24 >= len(value_22.cells):
                raise PortableFault(1, None)
            value_25 = value_22.cells[value_24]
            value_25 = value_25._value if not value_25._state else value_25.get()
            local_t2p_l325_70cef00322_25 = value_25
            value_27 = local_t2p_l319_55f9447d0a_1
            value_28 = local_t2p_l325_70cef00322_25
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "endContainer", True)
            value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_27, value_29, "Node", True)
            local_t2p_l326_c078a6d1d4_30 = value_30
            value_32 = local_t2p_l325_70cef00322_25
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "endOffset", True)
            local_t2p_l327_e6eb69a503_33 = value_33
            value_35 = local_t2p_l319_55f9447d0a_1
            value_36 = local_t2p_l325_70cef00322_25
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "startContainer", True)
            value_38 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_35, value_37, "Node", True)
            local_t2p_l328_670452ffce_38 = value_38
            value_40 = local_t2p_l325_70cef00322_25
            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "startOffset", True)
            local_t2p_l329_66e44cccec_41 = value_41
            value_43 = local_t2p_l329_66e44cccec_41
            value_44 = value_43.tag
            value_45 = value_44 == 0
            value_46 = value_45
            if not value_45:
                value_47 = local_t2p_l327_e6eb69a503_33
                value_48 = value_47.tag
                value_49 = value_48 == 0
                value_46 = value_49
            if value_46:
                value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "StaticRange requires two offsets", True)
                return value_50
            else:
                pass
            value_51 = local_t2p_l328_670452ffce_38
            value_52 = local_t2p_l329_66e44cccec_41
            value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_52, True)
            value_54 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_51, value_53)
            local_t2p_l330_a7a556d2e6_54 = _Cell(value_54)
            value_56 = local_t2p_l330_a7a556d2e6_54
            value_57 = value_56
            local_t2p_l331_04a0b96ad3_57 = value_57
            value_59 = local_t2p_l326_c078a6d1d4_30
            value_60 = local_t2p_l327_e6eb69a503_33
            value_61 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_60, True)
            value_62 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(value_59, value_61)
            local_t2p_l332_2e8e5cea2c_62 = _Cell(value_62)
            value_64 = local_t2p_l332_2e8e5cea2c_62
            value_65 = value_64
            local_t2p_l333_c4a0bbdee7_65 = value_65
            value_67 = local_t2p_l318_9016ab678c_0
            value_68 = local_t2p_l331_04a0b96ad3_57
            value_69 = local_t2p_l333_c4a0bbdee7_65
            value_70 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_67, value_68, value_69, True, True)
            return value_70
        else:
            pass
        value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'AbstractRange': Illegal constructor", True)
        return value_71
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5(state, local_t2p_l334_b526001ead_0, local_t2p_l335_a902c26e78_1, local_t2p_l336_38fbb941ca_2, local_t2p_l337_e2a8cb9c5b_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5"
    if not _by_value:
        local_t2p_l334_b526001ead_0 = local_t2p_l334_b526001ead_0._value if not local_t2p_l334_b526001ead_0._state else local_t2p_l334_b526001ead_0.get()
        local_t2p_l335_a902c26e78_1 = local_t2p_l335_a902c26e78_1._value if not local_t2p_l335_a902c26e78_1._state else local_t2p_l335_a902c26e78_1.get()
        local_t2p_l336_38fbb941ca_2 = local_t2p_l336_38fbb941ca_2._value if not local_t2p_l336_38fbb941ca_2._state else local_t2p_l336_38fbb941ca_2.get()
        local_t2p_l337_e2a8cb9c5b_3 = local_t2p_l337_e2a8cb9c5b_3._value if not local_t2p_l337_e2a8cb9c5b_3._state else local_t2p_l337_e2a8cb9c5b_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5, unit_557cc4ea44b0, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_b85747b5d5 = True
    try:
        value_5 = local_t2p_l334_b526001ead_0
        value_6 = local_t2p_l337_e2a8cb9c5b_3
        value_7 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_5, value_6, True)
        local_t2p_l338_73e917c1d2_7 = value_7
        value_9 = local_t2p_l336_38fbb941ca_2
        value_10 = value_9 == "collapsed"
        if value_10:
            value_11 = local_t2p_l338_73e917c1d2_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
            value_14 = local_t2p_l338_73e917c1d2_7
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            value_17 = fn_t2p_rt_browser_editable_ts_same_5416____03332ae093(state, value_13, value_16, True)
            value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_17, True)
            return value_18
        else:
            pass
        value_19 = local_t2p_l336_38fbb941ca_2
        value_20 = value_19 == "startContainer"
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l336_38fbb941ca_2
            value_23 = value_22 == "endContainer"
            value_21 = value_23
        if value_21:
            value_24 = local_t2p_l335_a902c26e78_1
            value_25 = local_t2p_l336_38fbb941ca_2
            value_26 = value_25 == "startContainer"
            if value_26:
                value_28 = local_t2p_l338_73e917c1d2_7
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_27 = value_32
            else:
                value_33 = local_t2p_l338_73e917c1d2_7
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33._value if not value_33._state else value_33.get()
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                value_27 = value_37
            value_38 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_24, value_27, True)
            return value_38
        else:
            pass
        value_39 = local_t2p_l336_38fbb941ca_2
        value_40 = value_39 == "startOffset"
        if value_40:
            value_42 = local_t2p_l338_73e917c1d2_7
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
            value_41 = value_46
        else:
            value_47 = local_t2p_l338_73e917c1d2_7
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
            value_41 = value_51
        value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_41, True)
        return value_52
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900(state, local_t2p_l339_697156627f_0, local_t2p_l340_8671252379_1, local_t2p_l341_e05c5baa67_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900"
    if not _by_value:
        local_t2p_l339_697156627f_0 = local_t2p_l339_697156627f_0._value if not local_t2p_l339_697156627f_0._state else local_t2p_l339_697156627f_0.get()
        local_t2p_l340_8671252379_1 = local_t2p_l340_8671252379_1._value if not local_t2p_l340_8671252379_1._state else local_t2p_l340_8671252379_1.get()
        local_t2p_l341_e05c5baa67_2 = local_t2p_l341_e05c5baa67_2._value if not local_t2p_l341_e05c5baa67_2._state else local_t2p_l341_e05c5baa67_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900, unit_557cc4ea44b0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1b14293900 = True
    try:
        value_4 = local_t2p_l339_697156627f_0
        value_5 = local_t2p_l341_e05c5baa67_2
        value_6 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_4, value_5, True)
        local_t2p_l342_b343c6b969_6 = value_6
        value_8 = local_t2p_l342_b343c6b969_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l340_8671252379_1
        value_13 = local_t2p_l340_8671252379_1
        value_14 = local_t2p_l342_b343c6b969_6
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        value_17 = local_t2p_l342_b343c6b969_6
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        value_20 = fn_t2p_rt_browser_editable_ts_common_5501___fb634d534c(state, value_13, value_16, value_19, True)
        value_21 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_12, value_20, True)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a(state, local_t2p_l343_a5205c3b57_0, local_t2p_l344_14dfc5db96_1, local_t2p_l345_3f7dd99a61_2, local_t2p_l346_6915abd1f2_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_6a8dd33f3a"
    if not _by_value:
        local_t2p_l343_a5205c3b57_0 = local_t2p_l343_a5205c3b57_0._value if not local_t2p_l343_a5205c3b57_0._state else local_t2p_l343_a5205c3b57_0.get()
        local_t2p_l344_14dfc5db96_1 = local_t2p_l344_14dfc5db96_1._value if not local_t2p_l344_14dfc5db96_1._state else local_t2p_l344_14dfc5db96_1.get()
        local_t2p_l345_3f7dd99a61_2 = local_t2p_l345_3f7dd99a61_2._value if not local_t2p_l345_3f7dd99a61_2._state else local_t2p_l345_3f7dd99a61_2.get()
        local_t2p_l346_6915abd1f2_3 = local_t2p_l346_6915abd1f2_3._value if not local_t2p_l346_6915abd1f2_3._state else local_t2p_l346_6915abd1f2_3.get()
    try:
        value_5 = local_t2p_l343_a5205c3b57_0
        value_6 = local_t2p_l345_3f7dd99a61_2
        value_7 = local_t2p_l344_14dfc5db96_1
        value_8 = local_t2p_l346_6915abd1f2_3
        value_9 = fn_t2p_rt_browser_editable_ts_rangeAction_1_b012ac181a(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, local_t2p_l350_8dda48208b_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708"
    if not _by_value:
        local_t2p_l347_8684e3be51_0 = local_t2p_l347_8684e3be51_0._value if not local_t2p_l347_8684e3be51_0._state else local_t2p_l347_8684e3be51_0.get()
        local_t2p_l348_5ae7dcd2e8_1 = local_t2p_l348_5ae7dcd2e8_1._value if not local_t2p_l348_5ae7dcd2e8_1._state else local_t2p_l348_5ae7dcd2e8_1.get()
        local_t2p_l349_5e2d6d5316_2 = local_t2p_l349_5e2d6d5316_2._value if not local_t2p_l349_5e2d6d5316_2._state else local_t2p_l349_5e2d6d5316_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1ece65c708 = True
    try:
        value_5 = local_t2p_l348_5ae7dcd2e8_1
        value_6 = local_t2p_l349_5e2d6d5316_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = Type_t2p_rt_browser_editable_ts_Point_3792____3948bf35a7(0.0, 0.0)
        local_t2p_l351_b2d5fd1391_8 = _Cell(value_8)
        value_10 = local_t2p_l351_b2d5fd1391_8
        value_11 = value_10
        local_t2p_l352_a99d0414e6_11 = value_11
        value_13 = local_t2p_l347_8684e3be51_0
        value_14 = local_t2p_l352_a99d0414e6_11
        value_15 = local_t2p_l352_a99d0414e6_11
        value_16 = fn_t2p_rt_browser_editable_ts_makeSpan_8049_9208c9d73e(state, value_13, value_14, value_15, False, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7(state, local_t2p_l353_e7ab0aad91_0, local_t2p_l354_3cc7795cc5_1, local_t2p_l355_f589554cb5_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2ec11233b7"
    if not _by_value:
        local_t2p_l353_e7ab0aad91_0 = local_t2p_l353_e7ab0aad91_0._value if not local_t2p_l353_e7ab0aad91_0._state else local_t2p_l353_e7ab0aad91_0.get()
        local_t2p_l354_3cc7795cc5_1 = local_t2p_l354_3cc7795cc5_1._value if not local_t2p_l354_3cc7795cc5_1._state else local_t2p_l354_3cc7795cc5_1.get()
        local_t2p_l355_f589554cb5_2 = local_t2p_l355_f589554cb5_2._value if not local_t2p_l355_f589554cb5_2._state else local_t2p_l355_f589554cb5_2.get()
    try:
        value_4 = local_t2p_l353_e7ab0aad91_0
        value_5 = local_t2p_l355_f589554cb5_2
        value_6 = fn_t2p_rt_browser_editable_ts_updateRanges__f40eadb649(state, value_4, value_5, True)
        value_7 = local_t2p_l354_3cc7795cc5_1
        value_8 = local_t2p_l355_f589554cb5_2
        if value_7 is None:
            raise PortableFault(1, None)
        value_9 = value_7.invoke(value_8)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_29b8741890 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6(state, local_t2p_l358_0a0b7adb78_0, local_t2p_l359_4d42653e51_1):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6"
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_93a85b2ff6 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'Selection': Illegal constructor", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b(state, local_t2p_l360_0fb3d2e78f_0, local_t2p_l361_5f6d7b4964_1, local_t2p_l362_879b73cb89_2, local_t2p_l363_609a962c3d_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b"
    if not _by_value:
        local_t2p_l360_0fb3d2e78f_0 = local_t2p_l360_0fb3d2e78f_0._value if not local_t2p_l360_0fb3d2e78f_0._state else local_t2p_l360_0fb3d2e78f_0.get()
        local_t2p_l361_5f6d7b4964_1 = local_t2p_l361_5f6d7b4964_1._value if not local_t2p_l361_5f6d7b4964_1._state else local_t2p_l361_5f6d7b4964_1.get()
        local_t2p_l362_879b73cb89_2 = local_t2p_l362_879b73cb89_2._value if not local_t2p_l362_879b73cb89_2._state else local_t2p_l362_879b73cb89_2.get()
        local_t2p_l363_609a962c3d_3 = local_t2p_l363_609a962c3d_3._value if not local_t2p_l363_609a962c3d_3._state else local_t2p_l363_609a962c3d_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_1d8eb0dd5b = True
    try:
        value_5 = local_t2p_l363_609a962c3d_3
        value_6 = local_t2p_l361_5f6d7b4964_1
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_6, True)
        value_8 = not (value_7)
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l360_0fb3d2e78f_0
        value_11 = local_t2p_l362_879b73cb89_2
        value_12 = fn_t2p_rt_browser_editable_ts_selectionFiel_7fbe40c516(state, value_10, value_11, True)
        return value_12
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959(state, local_t2p_l364_986e6144f4_0, local_t2p_l365_dc11485d25_1, local_t2p_l366_a68c10f84e_2, local_t2p_l367_14d9630820_3, local_t2p_l368_362cc58a57_4, local_t2p_l369_94f30f14f9_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959"
    if not _by_value:
        local_t2p_l364_986e6144f4_0 = local_t2p_l364_986e6144f4_0._value if not local_t2p_l364_986e6144f4_0._state else local_t2p_l364_986e6144f4_0.get()
        local_t2p_l365_dc11485d25_1 = local_t2p_l365_dc11485d25_1._value if not local_t2p_l365_dc11485d25_1._state else local_t2p_l365_dc11485d25_1.get()
        local_t2p_l366_a68c10f84e_2 = local_t2p_l366_a68c10f84e_2._value if not local_t2p_l366_a68c10f84e_2._state else local_t2p_l366_a68c10f84e_2.get()
        local_t2p_l367_14d9630820_3 = local_t2p_l367_14d9630820_3._value if not local_t2p_l367_14d9630820_3._state else local_t2p_l367_14d9630820_3.get()
        local_t2p_l368_362cc58a57_4 = local_t2p_l368_362cc58a57_4._value if not local_t2p_l368_362cc58a57_4._state else local_t2p_l368_362cc58a57_4.get()
        local_t2p_l369_94f30f14f9_5 = local_t2p_l369_94f30f14f9_5._value if not local_t2p_l369_94f30f14f9_5._state else local_t2p_l369_94f30f14f9_5.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_71cc3b8959 = True
    try:
        value_7 = local_t2p_l368_362cc58a57_4
        value_8 = local_t2p_l365_dc11485d25_1
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l364_986e6144f4_0
        value_13 = local_t2p_l366_a68c10f84e_2
        value_14 = local_t2p_l367_14d9630820_3
        value_15 = local_t2p_l369_94f30f14f9_5
        value_16 = fn_t2p_rt_browser_editable_ts_selectionActi_e7a3fec5c4(state, value_12, value_13, value_14, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673 = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, local_t2p_l374_9ec5c4477e_4, local_t2p_l375_d66d67585e_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
        local_t2p_l374_9ec5c4477e_4 = local_t2p_l374_9ec5c4477e_4._value if not local_t2p_l374_9ec5c4477e_4._state else local_t2p_l374_9ec5c4477e_4.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_18d0fa7673 = True
    try:
        value_7 = local_t2p_l374_9ec5c4477e_4
        value_8 = value_7.tag
        value_9 = value_8 != 0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l374_9ec5c4477e_4
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        value_14 = value_10
        if value_10:
            value_15 = local_t2p_l374_9ec5c4477e_4
            value_16 = local_t2p_l371_6ecd3c440e_1
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_15, value_16, True)
            value_18 = not (value_17)
            value_14 = value_18
        if value_14:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_19
        else:
            pass
        value_20 = local_t2p_l370_2b87c65c33_0
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a(state, local_t2p_l376_fb16f85676_0, local_t2p_l377_3c3776ac74_1, local_t2p_l378_4cbf8bf8ea_2, local_t2p_l379_bc5cb47596_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a"
    if not _by_value:
        local_t2p_l376_fb16f85676_0 = local_t2p_l376_fb16f85676_0._value if not local_t2p_l376_fb16f85676_0._state else local_t2p_l376_fb16f85676_0.get()
        local_t2p_l377_3c3776ac74_1 = local_t2p_l377_3c3776ac74_1._value if not local_t2p_l377_3c3776ac74_1._state else local_t2p_l377_3c3776ac74_1.get()
        local_t2p_l378_4cbf8bf8ea_2 = local_t2p_l378_4cbf8bf8ea_2._value if not local_t2p_l378_4cbf8bf8ea_2._state else local_t2p_l378_4cbf8bf8ea_2.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_2938facf1a = True
    try:
        value_5 = local_t2p_l376_fb16f85676_0
        value_6 = local_t2p_l378_4cbf8bf8ea_2
        value_7 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_6, "Document", True)
        value_8 = local_t2p_l377_3c3776ac74_1
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a = False
def fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, local_t2p_l382_eec980ca0d_2, local_t2p_l383_c3ad26a57c_3, local_t2p_l384_0b8bfe78f7_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a"
    if not _by_value:
        local_t2p_l380_2a14d53fa9_0 = local_t2p_l380_2a14d53fa9_0._value if not local_t2p_l380_2a14d53fa9_0._state else local_t2p_l380_2a14d53fa9_0.get()
        local_t2p_l381_1f63369ed3_1 = local_t2p_l381_1f63369ed3_1._value if not local_t2p_l381_1f63369ed3_1._state else local_t2p_l381_1f63369ed3_1.get()
        local_t2p_l382_eec980ca0d_2 = local_t2p_l382_eec980ca0d_2._value if not local_t2p_l382_eec980ca0d_2._state else local_t2p_l382_eec980ca0d_2.get()
        local_t2p_l383_c3ad26a57c_3 = local_t2p_l383_c3ad26a57c_3._value if not local_t2p_l383_c3ad26a57c_3._state else local_t2p_l383_c3ad26a57c_3.get()
    global _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_editable_ts_t2p_static_fn_08e89c107a = True
    try:
        value_6 = local_t2p_l382_eec980ca0d_2
        value_7 = local_t2p_l383_c3ad26a57c_3
        value_8 = fn_t2p_rt_browser_editable_ts_readSpan_6629_65795c0efb(state, value_6, value_7, True)
        local_t2p_l385_56d5c46ce1_8 = value_8
        value_10 = local_t2p_l385_56d5c46ce1_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l385_56d5c46ce1_8
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        local_t2p_l386_24bcf44e94_16 = value_16
        value_18 = local_t2p_l385_56d5c46ce1_8
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        local_t2p_l387_4172b1a838_20 = value_20
        value_22 = local_t2p_l380_2a14d53fa9_0
        value_23 = local_t2p_l386_24bcf44e94_16
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        value_26 = fn_t2p_rt_browser_editable_ts_ancestry_4991_d9fe68fbcc(state, value_22, value_25, True)
        local_t2p_l388_6f31287587_26 = value_26
        value_28 = local_t2p_l388_6f31287587_26
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = local_t2p_l388_6f31287587_26
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = len(value_31.cells)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = float(value_33)
        value_35 = value_34 - 1.0
        value_36 = value_35
        if math.isnan(value_36):
            value_36 = 0
        elif math.isinf(value_36):
            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
        else:
            value_36 = int(value_36)
        value_37 = int(value_36) & ((1 << 64) - 1)
        if value_37 < 0 or value_37 >= len(value_29.cells):
            raise PortableFault(1, None)
        value_38 = value_29.cells[value_37]
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = value_38 != 0.0
        if value_39:
            value_40 = local_t2p_l381_1f63369ed3_1
            value_41 = -(1.0)
            if value_40 is None:
                raise PortableFault(1, None)
            value_42 = value_40.invoke(value_41, 0.0, 0.0)
            return value_42
        else:
            pass
        value_43 = local_t2p_l380_2a14d53fa9_0
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
        value_46 = local_t2p_l386_24bcf44e94_16
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
        value_49 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_45, value_48, True)
        local_t2p_l389_3da7494dc8_49 = value_49
        value_51 = local_t2p_l386_24bcf44e94_16
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
        value_54 = local_t2p_l387_4172b1a838_20
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
        value_57 = value_53 == value_56
        if value_57:
            value_58 = local_t2p_l389_3da7494dc8_49
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
            value_61 = value_60 == "#text"
            if value_61:
                value_62 = local_t2p_l381_1f63369ed3_1
                value_63 = local_t2p_l386_24bcf44e94_16
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63._value if not value_63._state else value_63.get()
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                value_66 = local_t2p_l386_24bcf44e94_16
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                value_69 = local_t2p_l387_4172b1a838_20
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                if value_62 is None:
                    raise PortableFault(1, None)
                value_72 = value_62.invoke(value_65, value_68, value_71)
                return value_72
            else:
                pass
            value_73 = local_t2p_l386_24bcf44e94_16
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
            value_76 = local_t2p_l387_4172b1a838_20
            if value_76 is None:
                raise PortableFault(1, None)
            value_77 = value_76._value if not value_76._state else value_76.get()
            value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
            value_79 = value_75 == value_78
            if value_79:
                value_80 = local_t2p_l381_1f63369ed3_1
                value_81 = -(1.0)
                if value_80 is None:
                    raise PortableFault(1, None)
                value_82 = value_80.invoke(value_81, 0.0, 0.0)
                return value_82
            else:
                pass
            value_83 = local_t2p_l387_4172b1a838_20
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
            value_86 = local_t2p_l386_24bcf44e94_16
            if value_86 is None:
                raise PortableFault(1, None)
            value_87 = value_86._value if not value_86._state else value_86.get()
            value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
            value_89 = value_88 + 1.0
            value_90 = value_85 == value_89
            if value_90:
                value_91 = local_t2p_l389_3da7494dc8_49
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91._value if not value_91._state else value_91.get()
                value_93 = (value_92._fields[6].get() if value_92._addressed & (1 << 6) else value_92._fields[6])
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = local_t2p_l386_24bcf44e94_16
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                value_98 = value_97
                if math.isnan(value_98):
                    value_98 = 0
                elif math.isinf(value_98):
                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                else:
                    value_98 = int(value_98)
                value_99 = int(value_98) & ((1 << 64) - 1)
                if value_99 < 0 or value_99 >= len(value_94.cells):
                    raise PortableFault(1, None)
                value_100 = value_94.cells[value_99]
                value_100 = value_100._value if not value_100._state else value_100.get()
                local_t2p_l390_a7b6cdc305_100 = value_100
                value_102 = local_t2p_l380_2a14d53fa9_0
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
                value_105 = local_t2p_l390_a7b6cdc305_100
                value_106 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_104, value_105, True)
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                value_109 = value_108 == "#text"
                if value_109:
                    value_110 = local_t2p_l381_1f63369ed3_1
                    value_111 = local_t2p_l390_a7b6cdc305_100
                    value_112 = local_t2p_l380_2a14d53fa9_0
                    value_113 = local_t2p_l390_a7b6cdc305_100
                    value_114 = fn_t2p_rt_browser_editable_ts_limit_4565____cc341c2f59(state, value_112, value_113, True)
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_115 = value_110.invoke(value_111, 0.0, value_114)
                    return value_115
                else:
                    pass
                value_116 = local_t2p_l381_1f63369ed3_1
                value_117 = local_t2p_l390_a7b6cdc305_100
                value_118 = -(1.0)
                value_119 = -(1.0)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_120 = value_116.invoke(value_117, value_118, value_119)
                return value_120
            else:
                pass
        else:
            pass
        value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: range rectangles across text boxes require fragment union", True)
        return value_121
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_editable_ts_realms_4272___cb680d6e87(state):
    "Generated function: fn_t2p_rt_browser_editable_ts_realms_4272___cb680d6e87"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value
