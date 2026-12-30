# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6576656e74735f7473_s4a7342726f777365724576656e74735f31333639"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_swapEvent_db698a9b9c(self):
        return self._cell(0)

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(1)

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(2)

    @property
    def _slot_targets_26cafb9400(self):
        return self._cell(3)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(4)

    @property
    def _slot_report_845e918313(self):
        return self._cell(5)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(6)

    @property
    def _slot_signalCheck_f612fb1ad7(self):
        return self._cell(7)

    @property
    def _slot_signalListen_3227bf71d2(self):
        return self._cell(8)

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a = True
    try:
        local_t2p_l3_4724bf89c3_2 = 0.0
        while True:
            value_4 = local_t2p_l3_4724bf89c3_2
            value_5 = local_t2p_l1_135d58562b_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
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
                value_14 = local_t2p_l1_135d58562b_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l3_4724bf89c3_2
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
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = local_t2p_l2_2f5406a576_1
                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_23, value_24, True)
                if value_25:
                    value_26 = local_t2p_l1_135d58562b_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l3_4724bf89c3_2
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
                value_34 = local_t2p_l3_4724bf89c3_2
                value_35 = value_34 + 1.0
                local_t2p_l3_4724bf89c3_2 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = local_t2p_l2_2f5406a576_1
        value_37 = value_36.tag
        value_38 = value_37 == 7
        value_39 = value_38
        if value_38:
            value_40 = local_t2p_l2_2f5406a576_1
            if value_40.tag != 7:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
            value_44 = _storage._read_tag_f170232bf178d6(value_43, None)
            value_45 = value_44 == 37
            value_39 = value_45
        if value_39:
            value_46 = local_t2p_l1_135d58562b_0
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
            value_49 = local_t2p_l2_2f5406a576_1
            value_50 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_48, value_49, "Node", True)
            value_51 = local_t2p_l1_135d58562b_0
            value_52 = local_t2p_l2_2f5406a576_1
            value_53 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_51, value_52, True)
            return value_53
        else:
            pass
        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
        value_56 = local_t2p_l1_135d58562b_0
        if value_56 is None:
            raise PortableFault(1, None)
        value_57 = value_56._value if not value_56._state else value_56.get()
        value_58 = (value_57._fields[5].get() if value_57._addressed & (1 << 5) else value_57._fields[5])
        value_59 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_55, value_58, True)
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_1
        value_4 = local_t2p_l4_683efe3e44_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
        value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_3, value_6, True)
        local_t2p_l6_67104717c4_7 = value_7
        value_9 = None
        try:
            value_11 = local_t2p_l6_67104717c4_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        value_14 = local_t2p_l4_683efe3e44_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        if value_9 is not None:
            raise value_9
        value_10._cell(0).value = value_16
        value_17 = local_t2p_l4_683efe3e44_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = local_t2p_l6_67104717c4_7
        value_22 = value_20.capacity
        try:
            value_20.cells.append(_Cell(value_21))
            value_23 = len(value_20.cells)
            value_20.capacity = value_22 if value_23 <= value_22 else max(value_23, max(1, value_22 * 2))
            if value_20.capacity != value_22:
                value_20.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_24 = local_t2p_l6_67104717c4_7
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = True
    try:
        value_3 = local_t2p_l8_73d7c64049_1
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l7_cf2c831fd4_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
            value_9 = local_t2p_l8_73d7c64049_1
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543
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
            local_t2p_l9_48b1474cb7_14 = value_14
            value_16 = local_t2p_l9_48b1474cb7_14
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_20 != 0.0
            if value_21:
                value_22 = local_t2p_l9_48b1474cb7_14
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
        value_29 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_28, "", False, False, False, False, True)
        return value_29
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, local_t2p_l14_1e0578a88a_4, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
        local_t2p_l11_3de17e38ad_1 = local_t2p_l11_3de17e38ad_1._value if not local_t2p_l11_3de17e38ad_1._state else local_t2p_l11_3de17e38ad_1.get()
        local_t2p_l12_ce5cecb714_2 = local_t2p_l12_ce5cecb714_2._value if not local_t2p_l12_ce5cecb714_2._state else local_t2p_l12_ce5cecb714_2.get()
        local_t2p_l13_7c5e0b83ce_3 = local_t2p_l13_7c5e0b83ce_3._value if not local_t2p_l13_7c5e0b83ce_3._state else local_t2p_l13_7c5e0b83ce_3.get()
        local_t2p_l14_1e0578a88a_4 = local_t2p_l14_1e0578a88a_4._value if not local_t2p_l14_1e0578a88a_4._state else local_t2p_l14_1e0578a88a_4.get()
        local_t2p_l15_c11a0aeb31_5 = local_t2p_l15_c11a0aeb31_5._value if not local_t2p_l15_c11a0aeb31_5._state else local_t2p_l15_c11a0aeb31_5.get()
        local_t2p_l16_0ee134e0ea_6 = local_t2p_l16_0ee134e0ea_6._value if not local_t2p_l16_0ee134e0ea_6._state else local_t2p_l16_0ee134e0ea_6.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_b33da46ed721, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2 = True
    try:
        value_8 = local_t2p_l10_bfb1783f2d_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        value_11 = local_t2p_l11_3de17e38ad_1
        value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_10, value_11, True, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_12, value_13, True)
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_14, True)
        local_t2p_l17_abcbcd630c_15 = value_15
        value_17 = local_t2p_l17_abcbcd630c_15
        value_18 = value_17.tag
        value_19 = value_18 == 7
        if value_19:
            value_20 = None
            try:
                value_22 = local_t2p_l17_abcbcd630c_15
                if value_22.tag != 7:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_21 = value_24
            except PortableFault as value_25:
                value_20 = value_25
                value_21 = None
            if value_20 is not None:
                raise value_20
            value_21._cell(10).value = True
        else:
            pass
        value_26 = local_t2p_l17_abcbcd630c_15
        value_27 = local_t2p_l12_ce5cecb714_2
        value_28 = local_t2p_l13_7c5e0b83ce_3
        value_29 = local_t2p_l14_1e0578a88a_4
        value_30 = local_t2p_l15_c11a0aeb31_5
        value_31 = local_t2p_l16_0ee134e0ea_6
        value_32 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_26, value_27, value_28, value_29, value_30, value_31, True)
        local_t2p_l18_8601e4b9fd_32 = value_32
        value_34 = local_t2p_l17_abcbcd630c_15
        value_35 = value_34.tag
        value_36 = value_35 == 7
        if value_36:
            value_37 = local_t2p_l10_bfb1783f2d_0
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
            value_40 = local_t2p_l17_abcbcd630c_15
            if value_40.tag != 7:
                raise PortableFault(1, None)
            value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
            value_42 = local_t2p_l18_8601e4b9fd_32
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_43], 1)
            local_t2p_l19_4c1a73dcb3_44 = _Cell(value_44)
            value_46 = local_t2p_l19_4c1a73dcb3_44
            value_47 = value_46
            if not isinstance(value_39, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_39.check(state._heap, value_41, 1, "t2p: invalid weak-table handle")
            value_39.set_entry(value_41, value_47)
        else:
            pass
        value_48 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_6fffc10900(state, "Event.instance", True)
        local_t2p_l20_414de710bd_48 = value_48
        value_50 = local_t2p_l17_abcbcd630c_15
        value_51 = value_50.tag
        value_52 = value_51 == 7
        if value_52:
            local_t2p_l21_5df930dc86_52 = 0.0
            while True:
                value_54 = local_t2p_l21_5df930dc86_52
                value_55 = local_t2p_l20_414de710bd_48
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
                    value_62 = local_t2p_l20_414de710bd_48
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = local_t2p_l21_5df930dc86_52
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
                    local_t2p_l22_ac72df1520_67 = value_67
                    value_69 = local_t2p_l22_ac72df1520_67
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                    value_72 = value_71 == "isTrusted"
                    if value_72:
                        value_73 = local_t2p_l17_abcbcd630c_15
                        if value_73.tag != 7:
                            raise PortableFault(1, None)
                        value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = (value_75._fields[3].get() if value_75._addressed & (1 << 3) else value_75._fields[3])
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = local_t2p_l22_ac72df1520_67
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78._value if not value_78._state else value_78.get()
                        value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                        value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_80, True)
                        value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        value_83 = local_t2p_l22_ac72df1520_67
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_85 = (value_84._fields[9].get() if value_84._addressed & (1 << 9) else value_84._fields[9])
                        value_86 = local_t2p_l10_bfb1783f2d_0
                        value_87 = _Cell(value_86)
                        def value_88(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_89 = capture0._value if not capture0._state else capture0.get()
                                value_90 = _Cell(value_89)
                                return value_88(value_90)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c), (state, capture0,))
                        value_91 = value_88(value_87)
                        value_92 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, value_85, value_91, True)
                        value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        value_94 = local_t2p_l22_ac72df1520_67
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94._value if not value_94._state else value_94.get()
                        value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                        value_97 = local_t2p_l22_ac72df1520_67
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97._value if not value_97._state else value_97.get()
                        value_99 = (value_98._fields[4].get() if value_98._addressed & (1 << 4) else value_98._fields[4])
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_81, value_82, value_92, value_93, True, value_96, False, value_99, "")
                        local_t2p_l23_70c7383ef8_100 = _Cell(value_100)
                        value_102 = local_t2p_l23_70c7383ef8_100
                        value_103 = value_102
                        value_104 = value_77.capacity
                        try:
                            value_77.cells.append(_Cell(value_103))
                            value_105 = len(value_77.cells)
                            value_77.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                            if value_77.capacity != value_104:
                                value_77.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_106 = local_t2p_l21_5df930dc86_52
                    value_107 = value_106 + 1.0
                    local_t2p_l21_5df930dc86_52 = value_107
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_108 = local_t2p_l18_8601e4b9fd_32
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = False
def fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = True
    try:
        value_3 = local_t2p_l24_80c640f929_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l24_80c640f929_0
            value_8 = value_7.tag
            value_9 = value_8 != 0
            value_6 = value_9
        value_10 = value_6
        if value_6:
            value_11 = local_t2p_l24_80c640f929_0
            value_12 = value_11.tag
            value_13 = value_12 != 1
            value_10 = value_13
        if value_10:
            value_14 = local_t2p_l25_e68f9c066f_1
            value_15 = value_14 + "The provided value is not of type 'EventInit'."
            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = False
def fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = True
    try:
        value_3 = local_t2p_l26_3953cfda15_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_7 = local_t2p_l26_3953cfda15_0
            value_8 = local_t2p_l27_bbe1d21ecf_1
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

_linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = False
def fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    global _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l31_c45a39a612_4 = _Cell(value_4)
        value_6 = local_t2p_l31_c45a39a612_4
        value_7 = value_6
        local_t2p_l32_adacdc6612_7 = value_7
        value_9 = local_t2p_l28_fa5f01525c_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = local_t2p_l29_4c5d1997b2_1
        value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_11, value_12, "Node", True)
        local_t2p_l33_2273933e52_13 = value_13
        while True:
            value_15 = local_t2p_l33_2273933e52_13
            value_16 = value_15 >= 0.0
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l32_adacdc6612_7
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l28_fa5f01525c_0
                value_21 = local_t2p_l28_fa5f01525c_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = local_t2p_l33_2273933e52_13
                value_25 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_23, value_24, True)
                value_26 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_20, value_25, True)
                value_27 = value_19.capacity
                try:
                    value_19.cells.append(_Cell(value_26))
                    value_28 = len(value_19.cells)
                    value_19.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
                    if value_19.capacity != value_27:
                        value_19.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_29 = local_t2p_l33_2273933e52_13
                value_30 = value_29 == 0.0
                if value_30:
                    value_31 = local_t2p_l30_f4b3324412_2
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                    value_34 = value_33 != "load"
                    value_35 = value_34
                    if value_34:
                        value_36 = local_t2p_l28_fa5f01525c_0
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                        value_41 = value_40.tag
                        value_42 = value_41 != 1
                        value_35 = value_42
                    if value_35:
                        value_43 = local_t2p_l32_adacdc6612_7
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = local_t2p_l28_fa5f01525c_0
                        value_46 = local_t2p_l28_fa5f01525c_0
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46._value if not value_46._state else value_46.get()
                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48._value if not value_48._state else value_48.get()
                        value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                        value_51 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_45, value_50, True)
                        value_52 = value_44.capacity
                        try:
                            value_44.cells.append(_Cell(value_51))
                            value_53 = len(value_44.cells)
                            value_44.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                            if value_44.capacity != value_52:
                                value_44.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                    raise _Break()
                else:
                    pass
                value_54 = local_t2p_l28_fa5f01525c_0
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                value_59 = local_t2p_l33_2273933e52_13
                value_60 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_58, value_59, True)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60._value if not value_60._state else value_60.get()
                value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                local_t2p_l33_2273933e52_13 = value_62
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
        value_63 = local_t2p_l32_adacdc6612_7
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = False
def fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = True
    try:
        value_3 = local_t2p_l35_b2aa569bbd_1
        value_4 = local_t2p_l34_ff37ecc8ca_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_3, value_6, True)
        if value_7:
            return True
        else:
            pass
        value_8 = local_t2p_l35_b2aa569bbd_1
        value_9 = value_8.tag
        value_10 = value_9 != 7
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l35_b2aa569bbd_1
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
            value_16 = _storage._read_tag_f170232bf178d6(value_15, None)
            value_17 = value_16 != 37
            value_11 = value_17
        if value_11:
            return False
        else:
            pass
        value_18 = local_t2p_l34_ff37ecc8ca_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
        value_21 = local_t2p_l35_b2aa569bbd_1
        value_22 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_20, value_21, "Node", True)
        local_t2p_l36_817f2a98e4_22 = value_22
        value_24 = local_t2p_l34_ff37ecc8ca_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
        value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_28, 0.0, "html", True)
        local_t2p_l37_91a9f6584d_29 = value_29
        value_31 = local_t2p_l37_91a9f6584d_29
        value_32 = value_31 < 0.0
        if value_32:
            value_34 = -(1.0)
            value_33 = value_34
        else:
            value_35 = local_t2p_l34_ff37ecc8ca_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
            value_40 = local_t2p_l37_91a9f6584d_29
            value_41 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_39, value_40, "body", True)
            value_33 = value_41
        local_t2p_l38_1ba6fabe56_41 = value_33
        value_43 = local_t2p_l36_817f2a98e4_22
        value_44 = value_43 == 0.0
        value_45 = value_44
        if not value_44:
            value_46 = local_t2p_l36_817f2a98e4_22
            value_47 = local_t2p_l37_91a9f6584d_29
            value_48 = value_46 == value_47
            value_45 = value_48
        value_49 = value_45
        if not value_45:
            value_50 = local_t2p_l36_817f2a98e4_22
            value_51 = local_t2p_l38_1ba6fabe56_41
            value_52 = value_50 == value_51
            value_49 = value_52
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
    try:
        value_4 = local_t2p_l39_f5e4bdac94_0
        value_5 = local_t2p_l41_2e65edf862_2
        value_6 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_4, "Event", value_5, False, False, False, True, True)
        local_t2p_l42_cf6373f4d7_6 = value_6
        value_8 = local_t2p_l39_f5e4bdac94_0
        value_9 = local_t2p_l40_8779ef86a9_1
        value_10 = local_t2p_l42_cf6373f4d7_6
        value_11 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_8, value_9, value_10, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
    try:
        value_4 = local_t2p_l43_afdf41e8b9_0
        value_5 = local_t2p_l44_98e87f3811_1
        value_6 = local_t2p_l45_43479e4ff3_2
        value_7 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_4, value_5, value_6, True)
        local_t2p_l46_1d7e83e9bb_7 = value_7
        value_9 = local_t2p_l43_afdf41e8b9_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
        value_12 = local_t2p_l45_43479e4ff3_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l46_1d7e83e9bb_7
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1):
            def invoke():
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, capture0, capture1)
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                return value_16(value_18, value_20)
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9), (state, capture0, capture1,))
        value_21 = value_16(value_13, value_15)
        if value_11 is None:
            raise PortableFault(1, None)
        value_22 = value_11.invoke(value_21)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = False
def fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = True
    try:
        value_4 = local_t2p_l49_dfa465f779_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l47_e24738c294_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
        local_t2p_l50_a93244f920_11 = value_11
        value_13 = local_t2p_l50_a93244f920_11
        value_14 = local_t2p_l48_6e13c3f6c3_1
        value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7(state, value_13, value_14, True)
        local_t2p_l51_495981ac44_15 = value_15
        value_17 = local_t2p_l51_495981ac44_15
        value_18 = value_17 < 0.0
        if value_18:
            return None
        else:
            pass
        value_19 = local_t2p_l50_a93244f920_11
        value_20 = local_t2p_l51_495981ac44_15
        value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_19, value_20, "novalidate", True)
        value_22 = value_21.tag
        value_23 = value_22 == 1
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l50_a93244f920_11
            value_26 = local_t2p_l48_6e13c3f6c3_1
            value_27 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_25, value_26, "formnovalidate", True)
            value_28 = value_27.tag
            value_29 = value_28 == 1
            value_24 = value_29
        if value_24:
            value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: form submission requires interactive constraint validation", True)
            return None
        else:
            pass
        value_31 = local_t2p_l47_e24738c294_0
        value_32 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_31, "SubmitEvent", "submit", True, True, False, True, True)
        local_t2p_l52_4223434bf1_32 = value_32
        value_34 = None
        try:
            value_36 = local_t2p_l52_4223434bf1_32
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_35 = value_37
        except PortableFault as value_38:
            value_34 = value_38
            value_35 = None
        if value_34 is not None:
            raise value_34
        value_35._cell(0).value = True
        value_39 = None
        try:
            value_41 = local_t2p_l52_4223434bf1_32
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_40 = value_42
        except PortableFault as value_43:
            value_39 = value_43
            value_40 = None
        value_44 = local_t2p_l47_e24738c294_0
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
        value_47 = local_t2p_l48_6e13c3f6c3_1
        value_48 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_46, value_47, True)
        if value_39 is not None:
            raise value_39
        value_40._cell(1).value = value_48
        value_49 = local_t2p_l47_e24738c294_0
        value_50 = local_t2p_l47_e24738c294_0
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
        value_53 = local_t2p_l51_495981ac44_15
        value_54 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_52, value_53, True)
        value_55 = local_t2p_l52_4223434bf1_32
        value_56 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_49, value_54, value_55, True)
        value_57 = local_t2p_l52_4223434bf1_32
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[14].get() if value_58._addressed & (1 << 14) else value_58._fields[14])
        value_60 = not (value_59)
        if value_60:
            value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: uncancelled form submission requires document navigation", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
        local_t2p_l54_0591951947_1 = local_t2p_l54_0591951947_1._value if not local_t2p_l54_0591951947_1._state else local_t2p_l54_0591951947_1.get()
        local_t2p_l55_88de113ff7_2 = local_t2p_l55_88de113ff7_2._value if not local_t2p_l55_88de113ff7_2._state else local_t2p_l55_88de113ff7_2.get()
        local_t2p_l56_3eec12e389_3 = local_t2p_l56_3eec12e389_3._value if not local_t2p_l56_3eec12e389_3._state else local_t2p_l56_3eec12e389_3.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac, unit_51fda80c043a, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_b33da46ed721, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac = True
    try:
        value_5 = local_t2p_l54_0591951947_1
        value_6 = value_5.tag
        value_7 = value_6 == 0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l54_0591951947_1
            value_10 = value_9.tag
            value_11 = value_10 == 1
            value_8 = value_11
        if value_8:
            value_13 = local_t2p_l53_5fc9cb59f5_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
            value_12 = value_15
        else:
            value_16 = local_t2p_l54_0591951947_1
            value_12 = value_16
        local_t2p_l57_b6d032597d_16 = value_12
        value_18 = local_t2p_l53_5fc9cb59f5_0
        value_19 = local_t2p_l57_b6d032597d_16
        value_20 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_18, value_19, True)
        local_t2p_l58_6c79e4146d_20 = value_20
        value_22 = local_t2p_l56_3eec12e389_3
        value_23 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, "EventTarget", value_22, True)
        local_t2p_l59_1390630493_23 = value_23
        value_25 = local_t2p_l55_88de113ff7_2
        value_26 = local_t2p_l56_3eec12e389_3
        value_27 = value_26 == "dispatchEvent"
        if value_27:
            value_28 = 1.0
        else:
            value_28 = 2.0
        value_29 = local_t2p_l59_1390630493_23
        value_30 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_25, value_28, value_29, True)
        value_31 = local_t2p_l56_3eec12e389_3
        value_32 = value_31 == "dispatchEvent"
        if value_32:
            value_33 = local_t2p_l55_88de113ff7_2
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
            local_t2p_l60_9f8a8b22eb_37 = value_37
            value_39 = local_t2p_l60_9f8a8b22eb_37
            value_40 = value_39.tag
            value_41 = value_40 == 7
            value_42 = value_41
            if value_41:
                value_43 = local_t2p_l53_5fc9cb59f5_0
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                value_46 = local_t2p_l60_9f8a8b22eb_37
                if value_46.tag != 7:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
                if not isinstance(value_45, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_45.check(state._heap, value_47, 1, "t2p: invalid weak-table handle")
                value_48 = id(value_47) in value_45.entries
                value_42 = value_48
            local_t2p_l61_2f58a2b6a6_48 = value_42
            value_50 = local_t2p_l61_2f58a2b6a6_48
            value_51 = not (value_50)
            if value_51:
                value_52 = local_t2p_l59_1390630493_23
                value_53 = value_52 + "parameter 1 is not of type 'Event'."
                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_53, True)
                raise _Return(value_54)
            else:
                pass
            value_55 = local_t2p_l53_5fc9cb59f5_0
            value_56 = local_t2p_l55_88de113ff7_2
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = 0.0
            if math.isnan(value_58):
                value_58 = 0
            elif math.isinf(value_58):
                value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
            else:
                value_58 = int(value_58)
            value_59 = int(value_58) & ((1 << 64) - 1)
            if value_59 < 0 or value_59 >= len(value_57.cells):
                raise PortableFault(1, None)
            value_60 = value_57.cells[value_59]
            value_60 = value_60._value if not value_60._state else value_60.get()
            value_61 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_55, value_60, True)
            local_t2p_l62_b3013a9588_61 = value_61
            value_63 = local_t2p_l62_b3013a9588_61
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[12].get() if value_64._addressed & (1 << 12) else value_64._fields[12])
            if value_65:
                value_66 = local_t2p_l53_5fc9cb59f5_0
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                value_69 = local_t2p_l59_1390630493_23
                value_70 = value_69 + "The event is already being dispatched."
                value_71 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_68, "InvalidStateError", value_70, True)
                raise _Thrown("_exception_e18b50ad06c684", value_71, True)
            else:
                pass
            value_72 = None
            try:
                value_74 = local_t2p_l62_b3013a9588_61
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74._value if not value_74._state else value_74.get()
                value_73 = value_75
            except PortableFault as value_76:
                value_72 = value_76
                value_73 = None
            if value_72 is not None:
                raise value_72
            value_73._cell(8).value = False
            value_77 = local_t2p_l58_6c79e4146d_20
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
            value_80 = value_79.tag
            value_81 = value_80 == 7
            value_82 = value_81
            if value_81:
                value_83 = local_t2p_l58_6c79e4146d_20
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                if value_85.tag != 7:
                    raise PortableFault(1, None)
                value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = (value_87._fields[6].get() if value_87._addressed & (1 << 6) else value_87._fields[6])
                value_89 = _storage._read_tag_f170232bf178d6(value_88, None)
                value_90 = value_89 == 37
                value_82 = value_90
            if value_82:
                value_91 = local_t2p_l53_5fc9cb59f5_0
                value_92 = local_t2p_l58_6c79e4146d_20
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                value_95 = local_t2p_l62_b3013a9588_61
                value_96 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_91, value_94, value_95, True)
                local_t2p_l63_db453540ac_96 = value_96
                value_98 = local_t2p_l53_5fc9cb59f5_0
                if value_98 is None:
                    raise PortableFault(1, None)
                value_99 = value_98._value if not value_98._state else value_98.get()
                value_100 = (value_99._fields[6].get() if value_99._addressed & (1 << 6) else value_99._fields[6])
                value_101 = local_t2p_l62_b3013a9588_61
                value_102 = _Cell(value_101)
                value_103 = local_t2p_l63_db453540ac_96
                value_104 = _Cell(value_103)
                def value_105(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, capture0, capture1)
                    def clone():
                        value_106 = capture0._value if not capture0._state else capture0.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture1._value if not capture1._state else capture1.get()
                        value_109 = _Cell(value_108)
                        return value_105(value_107, value_109)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed), (state, capture0, capture1,))
                value_110 = value_105(value_102, value_104)
                if value_100 is None:
                    raise PortableFault(1, None)
                value_111 = value_100.invoke(value_110)
                raise _Return(value_111)
            else:
                pass
            value_112 = local_t2p_l53_5fc9cb59f5_0
            if value_112 is None:
                raise PortableFault(1, None)
            value_113 = value_112._value if not value_112._state else value_112.get()
            value_114 = (value_113._fields[6].get() if value_113._addressed & (1 << 6) else value_113._fields[6])
            value_115 = local_t2p_l58_6c79e4146d_20
            value_116 = _Cell(value_115)
            value_117 = local_t2p_l62_b3013a9588_61
            value_118 = _Cell(value_117)
            def value_119(capture0, capture1):
                def invoke():
                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, capture0, capture1)
                def clone():
                    value_120 = capture0._value if not capture0._state else capture0.get()
                    value_121 = _Cell(value_120)
                    value_122 = capture1._value if not capture1._state else capture1.get()
                    value_123 = _Cell(value_122)
                    return value_119(value_121, value_123)
                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d), (state, capture0, capture1,))
            value_124 = value_119(value_116, value_118)
            if value_114 is None:
                raise PortableFault(1, None)
            value_125 = value_114.invoke(value_124)
            raise _Return(value_125)
        else:
            pass
        value_126 = local_t2p_l55_88de113ff7_2
        if value_126 is None:
            raise PortableFault(1, None)
        value_127 = value_126._value if not value_126._state else value_126.get()
        value_128 = 0.0
        if math.isnan(value_128):
            value_128 = 0
        elif math.isinf(value_128):
            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
        else:
            value_128 = int(value_128)
        value_129 = int(value_128) & ((1 << 64) - 1)
        if value_129 < 0 or value_129 >= len(value_127.cells):
            raise PortableFault(1, None)
        value_130 = value_127.cells[value_129]
        value_130 = value_130._value if not value_130._state else value_130.get()
        value_131 = local_t2p_l59_1390630493_23
        value_132 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_130, value_131, True)
        local_t2p_l64_adcd6ff785_132 = value_132
        value_134 = local_t2p_l55_88de113ff7_2
        if value_134 is None:
            raise PortableFault(1, None)
        value_135 = value_134._value if not value_134._state else value_134.get()
        value_136 = 1.0
        if math.isnan(value_136):
            value_136 = 0
        elif math.isinf(value_136):
            value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
        else:
            value_136 = int(value_136)
        value_137 = int(value_136) & ((1 << 64) - 1)
        if value_137 < 0 or value_137 >= len(value_135.cells):
            raise PortableFault(1, None)
        value_138 = value_135.cells[value_137]
        value_138 = value_138._value if not value_138._state else value_138.get()
        local_t2p_l65_f9c133897b_138 = value_138
        value_140 = local_t2p_l55_88de113ff7_2
        value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_140, 2.0, True)
        local_t2p_l66_5e235f308e_141 = value_141
        value_143 = local_t2p_l65_f9c133897b_138
        value_144 = value_143.tag
        value_145 = value_144 != 7
        value_146 = value_145
        if value_145:
            value_147 = local_t2p_l65_f9c133897b_138
            value_148 = value_147.tag
            value_149 = value_148 != 1
            value_146 = value_149
        value_150 = value_146
        if value_146:
            value_151 = local_t2p_l65_f9c133897b_138
            value_152 = value_151.tag
            value_153 = value_152 != 0
            value_150 = value_153
        if value_150:
            value_154 = local_t2p_l59_1390630493_23
            value_155 = value_154 + "parameter 2 is not of type 'Object'."
            value_156 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_155, True)
            raise _Return(value_156)
        else:
            pass
        local_t2p_l67_c324e1f797_156 = False
        local_t2p_l68_7c1e8a52bd_157 = False
        local_t2p_l69_b7c6e616fa_158 = False
        local_t2p_l70_df915044d4_159 = False
        local_t2p_l71_410ee583b3_160 = False
        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        local_t2p_l72_8a8b358134_162 = _Cell(value_162)
        value_164 = local_t2p_l66_5e235f308e_141
        value_165 = value_164.tag
        value_166 = value_165 == 7
        if value_166:
            value_167 = local_t2p_l66_5e235f308e_141
            value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_167, "capture", True)
            value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_168, True)
            local_t2p_l67_c324e1f797_156 = value_169
            value_170 = local_t2p_l56_3eec12e389_3
            value_171 = value_170 == "addEventListener"
            if value_171:
                value_172 = local_t2p_l66_5e235f308e_141
                value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "once", True)
                value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_173, True)
                local_t2p_l68_7c1e8a52bd_157 = value_174
                value_175 = local_t2p_l66_5e235f308e_141
                value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_175, "passive", True)
                local_t2p_l73_0c46b7f83c_176 = value_176
                value_178 = local_t2p_l73_0c46b7f83c_176
                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_178, True)
                local_t2p_l69_b7c6e616fa_158 = value_179
                value_180 = local_t2p_l73_0c46b7f83c_176
                value_181 = value_180.tag
                value_182 = value_181 != 0
                local_t2p_l70_df915044d4_159 = value_182
                value_183 = local_t2p_l66_5e235f308e_141
                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_183, "signal", True)
                local_t2p_l72_8a8b358134_162._value = value_184
                local_t2p_l72_8a8b358134_162._state = 0
                value_185 = local_t2p_l72_8a8b358134_162._value if not local_t2p_l72_8a8b358134_162._state else local_t2p_l72_8a8b358134_162.get()
                value_186 = value_185.tag
                value_187 = value_186 != 0
                if value_187:
                    def value_188():
                        nonlocal local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l59_1390630493_23, local_t2p_l64_adcd6ff785_132, local_t2p_l67_c324e1f797_156, local_t2p_l68_7c1e8a52bd_157, local_t2p_l69_b7c6e616fa_158, local_t2p_l70_df915044d4_159, local_t2p_l71_410ee583b3_160
                        value_189 = local_t2p_l53_5fc9cb59f5_0
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189._value if not value_189._state else value_189.get()
                        value_191 = (value_190._fields[7].get() if value_190._addressed & (1 << 7) else value_190._fields[7])
                        value_192 = local_t2p_l72_8a8b358134_162._value if not local_t2p_l72_8a8b358134_162._state else local_t2p_l72_8a8b358134_162.get()
                        value_193 = local_t2p_l59_1390630493_23
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_194 = value_191.invoke(value_192, value_193)
                        local_t2p_l71_410ee583b3_160 = value_194
                    value_188()
                else:
                    pass
            else:
                pass
        else:
            value_195 = local_t2p_l66_5e235f308e_141
            value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_195, True)
            local_t2p_l67_c324e1f797_156 = value_196
        value_197 = local_t2p_l65_f9c133897b_138
        value_198 = value_197.tag
        value_199 = value_198 == 1
        value_200 = value_199
        if not value_199:
            value_201 = local_t2p_l65_f9c133897b_138
            value_202 = value_201.tag
            value_203 = value_202 == 0
            value_200 = value_203
        if value_200:
            value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_204)
        else:
            pass
        value_205 = local_t2p_l71_410ee583b3_160
        if value_205:
            value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            raise _Return(value_206)
        else:
            pass
        value_207 = local_t2p_l56_3eec12e389_3
        value_208 = value_207 == "addEventListener"
        value_209 = value_208
        if value_208:
            value_210 = local_t2p_l70_df915044d4_159
            value_211 = not (value_210)
            value_209 = value_211
        value_212 = value_209
        if value_209:
            value_213 = local_t2p_l53_5fc9cb59f5_0
            value_214 = local_t2p_l58_6c79e4146d_20
            if value_214 is None:
                raise PortableFault(1, None)
            value_215 = value_214._value if not value_214._state else value_214.get()
            value_216 = (value_215._fields[1].get() if value_215._addressed & (1 << 1) else value_215._fields[1])
            value_217 = fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, value_213, value_216, True)
            value_212 = value_217
        value_218 = value_212
        if value_212:
            value_219 = local_t2p_l64_adcd6ff785_132
            value_220 = value_219 == "wheel"
            value_221 = value_220
            if not value_220:
                value_222 = local_t2p_l64_adcd6ff785_132
                value_223 = value_222 == "mousewheel"
                value_221 = value_223
            value_224 = value_221
            if not value_221:
                value_225 = local_t2p_l64_adcd6ff785_132
                value_226 = value_225 == "touchstart"
                value_224 = value_226
            value_227 = value_224
            if not value_224:
                value_228 = local_t2p_l64_adcd6ff785_132
                value_229 = value_228 == "touchmove"
                value_227 = value_229
            value_218 = value_227
        if value_218:
            local_t2p_l69_b7c6e616fa_158 = True
        else:
            pass
        value_230 = local_t2p_l56_3eec12e389_3
        value_231 = value_230 == "addEventListener"
        if value_231:
            value_232 = local_t2p_l72_8a8b358134_162._value if not local_t2p_l72_8a8b358134_162._state else local_t2p_l72_8a8b358134_162.get()
            value_233 = value_232.tag
            value_234 = value_233 == 0
            if value_234:
                value_235 = local_t2p_l58_6c79e4146d_20
                value_236 = local_t2p_l64_adcd6ff785_132
                value_237 = local_t2p_l65_f9c133897b_138
                value_238 = local_t2p_l67_c324e1f797_156
                value_239 = local_t2p_l68_7c1e8a52bd_157
                value_240 = local_t2p_l69_b7c6e616fa_158
                value_241 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_235, value_236, value_237, value_238, value_239, value_240, True)
            else:
                value_242 = local_t2p_l53_5fc9cb59f5_0
                if value_242 is None:
                    raise PortableFault(1, None)
                value_243 = value_242._value if not value_242._state else value_242.get()
                value_244 = (value_243._fields[8].get() if value_243._addressed & (1 << 8) else value_243._fields[8])
                value_245 = local_t2p_l72_8a8b358134_162._value if not local_t2p_l72_8a8b358134_162._state else local_t2p_l72_8a8b358134_162.get()
                value_246 = local_t2p_l58_6c79e4146d_20
                value_247 = local_t2p_l64_adcd6ff785_132
                value_248 = local_t2p_l65_f9c133897b_138
                value_249 = local_t2p_l67_c324e1f797_156
                value_250 = local_t2p_l68_7c1e8a52bd_157
                value_251 = local_t2p_l69_b7c6e616fa_158
                if value_244 is None:
                    raise PortableFault(1, None)
                value_252 = value_244.invoke(value_245, value_246, value_247, value_248, value_249, value_250, value_251)
        else:
            value_253 = local_t2p_l58_6c79e4146d_20
            value_254 = local_t2p_l64_adcd6ff785_132
            value_255 = local_t2p_l65_f9c133897b_138
            value_256 = local_t2p_l67_c324e1f797_156
            value_257 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_253, value_254, value_255, value_256, True)
        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        raise _Return(value_258)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l76_7abea40ec6_2 = local_t2p_l76_7abea40ec6_2._value if not local_t2p_l76_7abea40ec6_2._state else local_t2p_l76_7abea40ec6_2.get()
    try:
        value_4 = local_t2p_l74_dfd2936577_0
        value_5 = local_t2p_l75_8904cfc5f1_1
        value_6 = local_t2p_l76_7abea40ec6_2
        def value_7():
            def invoke(argument0):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584), (state, ))
        value_8 = value_7()
        value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_4, value_5, value_6, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
        local_t2p_l79_e582939d8a_2 = local_t2p_l79_e582939d8a_2._value if not local_t2p_l79_e582939d8a_2._state else local_t2p_l79_e582939d8a_2.get()
        local_t2p_l80_57d75c6e32_3 = local_t2p_l80_57d75c6e32_3._value if not local_t2p_l80_57d75c6e32_3._state else local_t2p_l80_57d75c6e32_3.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = True
    try:
        value_5 = local_t2p_l77_93acd82ba8_0
        value_6 = local_t2p_l78_74f2c69a00_1
        value_7 = local_t2p_l79_e582939d8a_2
        value_8 = local_t2p_l80_57d75c6e32_3
        value_9 = _Vector([], 0)
        local_t2p_l81_ac80d6242e_9 = _Cell(value_9)
        value_11 = local_t2p_l81_ac80d6242e_9
        value_12 = value_11
        value_13 = _WeakMap(state._heap)
        def value_14():
            def invoke(argument0):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, _Cell(argument0))
            def clone():
                return value_14()
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122), (state, ))
        value_15 = value_14()
        def value_16():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_16()
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98), (state, ))
        value_17 = value_16()
        def value_18():
            def invoke(argument0, argument1, argument2, argument3, argument4, argument5, argument6):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                return value_18()
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3), (state, ))
        value_19 = value_18()
        value_20 = Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(value_8, value_5, value_6, value_12, value_13, value_7, value_15, value_17, value_19)
        local_t2p_l82_620cd159b2_20 = _Cell(value_20)
        value_22 = local_t2p_l82_620cd159b2_20
        value_23 = value_22
        local_t2p_l83_8862fa430a_23 = value_23
        value_25 = local_t2p_l83_8862fa430a_23
        value_26 = local_t2p_l78_74f2c69a00_1
        value_27 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_25, value_26, True)
        value_28 = local_t2p_l77_93acd82ba8_0
        value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_28, "EventTarget", True, True)
        local_t2p_l84_b80febd6a6_29 = value_29
        value_31 = _Cell("addEventListener")
        value_32 = _Cell("removeEventListener")
        value_33 = _Cell("dispatchEvent")
        value_34 = _Vector([value_31, value_32, value_33], 3)
        local_t2p_l85_d19e62c43f_34 = _Cell(value_34)
        value_36 = local_t2p_l85_d19e62c43f_34
        value_37 = value_36
        local_t2p_l86_e42fdd540d_37 = value_37
        local_t2p_l87_b8501ed3b0_38 = 0.0
        while True:
            value_40 = local_t2p_l87_b8501ed3b0_38
            value_41 = local_t2p_l86_e42fdd540d_37
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = len(value_42.cells)
            value_44 = int(value_43) & ((1 << 64) - 1)
            value_45 = float(value_44)
            value_46 = value_40 < value_45
            value_47 = value_46
            if not value_47:
                break
            try:
                value_48 = local_t2p_l86_e42fdd540d_37
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = local_t2p_l87_b8501ed3b0_38
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_53 = value_49.cells[value_52]
                value_53 = value_53._value if not value_53._state else value_53.get()
                local_t2p_l88_53a4f681e3_53 = value_53
                value_55 = local_t2p_l84_b80febd6a6_29
                value_56 = local_t2p_l88_53a4f681e3_53
                value_57 = local_t2p_l83_8862fa430a_23
                value_58 = _Cell(value_57)
                value_59 = local_t2p_l88_53a4f681e3_53
                value_60 = _Cell(value_59)
                def value_61(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_62 = capture0._value if not capture0._state else capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1._value if not capture1._state else capture1.get()
                        value_65 = _Cell(value_64)
                        return value_61(value_63, value_65)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de), (state, capture0, capture1,))
                value_66 = value_61(value_58, value_60)
                value_67 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_55, "EventTarget.prototype", value_56, "value", value_66, True)
                local_t2p_l89_8ab40717a2_67 = value_67
                value_69 = local_t2p_l78_74f2c69a00_1
                value_70 = value_69.tag
                value_71 = value_70 == 7
                if value_71:
                    local_t2p_l90_7eadb0def4_71 = 0.0
                    while True:
                        value_73 = local_t2p_l90_7eadb0def4_71
                        value_74 = local_t2p_l78_74f2c69a00_1
                        if value_74.tag != 7:
                            raise PortableFault(1, None)
                        value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = (value_76._fields[3].get() if value_76._addressed & (1 << 3) else value_76._fields[3])
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_79 = len(value_78.cells)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        value_81 = float(value_80)
                        value_82 = value_73 < value_81
                        value_83 = value_82
                        if not value_83:
                            break
                        try:
                            value_84 = local_t2p_l78_74f2c69a00_1
                            if value_84.tag != 7:
                                raise PortableFault(1, None)
                            value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85._value if not value_85._state else value_85.get()
                            value_87 = (value_86._fields[3].get() if value_86._addressed & (1 << 3) else value_86._fields[3])
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87._value if not value_87._state else value_87.get()
                            value_89 = local_t2p_l90_7eadb0def4_71
                            value_90 = value_89
                            if math.isnan(value_90):
                                value_90 = 0
                            elif math.isinf(value_90):
                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                            else:
                                value_90 = int(value_90)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            if value_91 < 0 or value_91 >= len(value_88.cells):
                                raise PortableFault(1, None)
                            value_92 = value_88.cells[value_91]
                            value_92 = value_92._value if not value_92._state else value_92.get()
                            local_t2p_l91_73f9084c56_92 = value_92
                            value_94 = local_t2p_l91_73f9084c56_92
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_95 = value_94._value if not value_94._state else value_94.get()
                            value_96 = (value_95._fields[0].get() if value_95._addressed & (1 << 0) else value_95._fields[0])
                            value_97 = value_96.tag
                            value_98 = value_97 == 4
                            value_99 = value_98
                            if value_98:
                                value_100 = local_t2p_l91_73f9084c56_92
                                if value_100 is None:
                                    raise PortableFault(1, None)
                                value_101 = value_100._value if not value_100._state else value_100.get()
                                value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                if value_102.tag != 4:
                                    raise PortableFault(1, None)
                                value_103 = (value_102._payload[0] if type(value_102._payload) is tuple else value_102._payload[0].get())
                                value_104 = local_t2p_l88_53a4f681e3_53
                                value_105 = value_103 == value_104
                                value_99 = value_105
                            if value_99:
                                def value_106():
                                    nonlocal local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l87_b8501ed3b0_38, local_t2p_l88_53a4f681e3_53, local_t2p_l90_7eadb0def4_71
                                    value_107 = None
                                    try:
                                        value_109 = local_t2p_l91_73f9084c56_92
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109._value if not value_109._state else value_109.get()
                                        value_108 = value_110
                                    except PortableFault as value_111:
                                        value_107 = value_111
                                        value_108 = None
                                    value_112 = local_t2p_l89_8ab40717a2_67
                                    if value_107 is not None:
                                        raise value_107
                                    value_108._cell(1).value = value_112
                                    value_113 = None
                                    try:
                                        value_115 = local_t2p_l91_73f9084c56_92
                                        if value_115 is None:
                                            raise PortableFault(1, None)
                                        value_116 = value_115._value if not value_115._state else value_115.get()
                                        value_114 = value_116
                                    except PortableFault as value_117:
                                        value_113 = value_117
                                        value_114 = None
                                    if value_113 is not None:
                                        raise value_113
                                    value_114._cell(8).value = ""
                                value_106()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_118 = local_t2p_l90_7eadb0def4_71
                            value_119 = value_118 + 1.0
                            local_t2p_l90_7eadb0def4_71 = value_119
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
                value_120 = local_t2p_l87_b8501ed3b0_38
                value_121 = value_120 + 1.0
                local_t2p_l87_b8501ed3b0_38 = value_121
            except _Continue:
                continue
            except _Break:
                break
        value_122 = local_t2p_l77_93acd82ba8_0
        value_123 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_122, "EventTarget", False, True)
        local_t2p_l92_887e886a3b_123 = value_123
        value_125 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "EventTarget", True)
        local_t2p_l93_bae8f70828_125 = value_125
        value_127 = local_t2p_l92_887e886a3b_123
        value_128 = value_127.tag
        value_129 = value_128 == 7
        if value_129:
            value_130 = None
            try:
                value_132 = local_t2p_l92_887e886a3b_123
                if value_132.tag != 7:
                    raise PortableFault(1, None)
                value_133 = (value_132._payload[0] if type(value_132._payload) is tuple else value_132._payload[0].get())
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_131 = value_134
            except PortableFault as value_135:
                value_130 = value_135
                value_131 = None
            value_136 = "EventTarget"
            def value_137():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_137()
                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976), (state, ))
            value_138 = value_137()
            value_139 = value_138
            value_140 = local_t2p_l83_8862fa430a_23
            value_141 = _Cell(value_140)
            def value_142(capture0):
                def invoke(argument1, argument2):
                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_143 = capture0._value if not capture0._state else capture0.get()
                    value_144 = _Cell(value_143)
                    return value_142(value_144)
                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31), (state, capture0,))
            value_145 = value_142(value_141)
            value_146 = value_145
            value_147 = local_t2p_l93_bae8f70828_125
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147._value if not value_147._state else value_147.get()
            value_149 = (value_148._fields[2].get() if value_148._addressed & (1 << 2) else value_148._fields[2])
            value_150 = value_149
            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_136, value_139, value_146, value_150,))
            if value_130 is not None:
                raise value_130
            value_131._cell(6).value = _storage._store_f170232bf178d6(value_131._cell(6).value, value_151)
        else:
            pass
        value_152 = local_t2p_l77_93acd82ba8_0
        value_153 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_152, "Event", True, True)
        local_t2p_l94_457d2acd90_153 = value_153
        value_155 = local_t2p_l77_93acd82ba8_0
        value_156 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_155, "Event", False, True)
        local_t2p_l95_83189293b8_156 = value_156
        value_158 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, "Event", True)
        local_t2p_l96_15cb31a92e_158 = value_158
        value_160 = local_t2p_l95_83189293b8_156
        value_161 = value_160.tag
        value_162 = value_161 == 7
        if value_162:
            value_163 = None
            try:
                value_165 = local_t2p_l95_83189293b8_156
                if value_165.tag != 7:
                    raise PortableFault(1, None)
                value_166 = (value_165._payload[0] if type(value_165._payload) is tuple else value_165._payload[0].get())
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166._value if not value_166._state else value_166.get()
                value_164 = value_167
            except PortableFault as value_168:
                value_163 = value_168
                value_164 = None
            value_169 = "Event"
            def value_170():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_170()
                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6), (state, ))
            value_171 = value_170()
            value_172 = value_171
            value_173 = local_t2p_l83_8862fa430a_23
            value_174 = _Cell(value_173)
            def value_175(capture0):
                def invoke(argument1, argument2):
                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, capture0, _Cell(argument1), _Cell(argument2))
                def clone():
                    value_176 = capture0._value if not capture0._state else capture0.get()
                    value_177 = _Cell(value_176)
                    return value_175(value_177)
                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3), (state, capture0,))
            value_178 = value_175(value_174)
            value_179 = value_178
            value_180 = local_t2p_l96_15cb31a92e_158
            if value_180 is None:
                raise PortableFault(1, None)
            value_181 = value_180._value if not value_180._state else value_180.get()
            value_182 = (value_181._fields[2].get() if value_181._addressed & (1 << 2) else value_181._fields[2])
            value_183 = value_182
            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_169, value_172, value_179, value_183,))
            if value_163 is not None:
                raise value_163
            value_164._cell(6).value = _storage._store_f170232bf178d6(value_164._cell(6).value, value_184)
        else:
            pass
        value_185 = local_t2p_l77_93acd82ba8_0
        value_186 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_185, "SubmitEvent", True, True)
        value_187 = local_t2p_l83_8862fa430a_23
        value_188 = _Cell(value_187)
        def value_189(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_190 = capture0._value if not capture0._state else capture0.get()
                value_191 = _Cell(value_190)
                return value_189(value_191)
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9), (state, capture0,))
        value_192 = value_189(value_188)
        value_193 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_186, "SubmitEvent.prototype", "submitter", "get", value_192, True)
        value_194 = [_Cell(item) for item in ("type", "target", "srcElement", "currentTarget", "eventPhase", "bubbles", "cancelable", "composed", "defaultPrevented", "cancelBubble", "returnValue",)]
        value_195 = _Vector(value_194, 11)
        local_t2p_l97_710aa6b62f_195 = _Cell(value_195)
        value_197 = local_t2p_l97_710aa6b62f_195
        value_198 = value_197
        local_t2p_l98_fb80d8a83a_198 = value_198
        local_t2p_l99_92f082e013_199 = 0.0
        while True:
            value_201 = local_t2p_l99_92f082e013_199
            value_202 = local_t2p_l98_fb80d8a83a_198
            if value_202 is None:
                raise PortableFault(1, None)
            value_203 = value_202._value if not value_202._state else value_202.get()
            value_204 = len(value_203.cells)
            value_205 = int(value_204) & ((1 << 64) - 1)
            value_206 = float(value_205)
            value_207 = value_201 < value_206
            value_208 = value_207
            if not value_208:
                break
            try:
                value_209 = local_t2p_l98_fb80d8a83a_198
                if value_209 is None:
                    raise PortableFault(1, None)
                value_210 = value_209._value if not value_209._state else value_209.get()
                value_211 = local_t2p_l99_92f082e013_199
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
                local_t2p_l100_b145b592de_214 = value_214
                value_216 = local_t2p_l94_457d2acd90_153
                value_217 = local_t2p_l100_b145b592de_214
                value_218 = local_t2p_l83_8862fa430a_23
                value_219 = _Cell(value_218)
                value_220 = local_t2p_l100_b145b592de_214
                value_221 = _Cell(value_220)
                def value_222(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_223 = capture0._value if not capture0._state else capture0.get()
                        value_224 = _Cell(value_223)
                        value_225 = capture1._value if not capture1._state else capture1.get()
                        value_226 = _Cell(value_225)
                        return value_222(value_224, value_226)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff), (state, capture0, capture1,))
                value_227 = value_222(value_219, value_221)
                value_228 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_216, "Event.prototype", value_217, "get", value_227, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_229 = local_t2p_l99_92f082e013_199
                value_230 = value_229 + 1.0
                local_t2p_l99_92f082e013_199 = value_230
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l101_11840e347f_230 = 0.0
        while True:
            value_232 = local_t2p_l101_11840e347f_230
            value_233 = value_232 < 2.0
            value_234 = value_233
            if not value_234:
                break
            try:
                value_235 = local_t2p_l101_11840e347f_230
                value_236 = value_235 == 0.0
                if value_236:
                    value_237 = "cancelBubble"
                else:
                    value_237 = "returnValue"
                local_t2p_l102_cfdbf1cea5_237 = value_237
                value_239 = local_t2p_l94_457d2acd90_153
                value_240 = local_t2p_l102_cfdbf1cea5_237
                value_241 = local_t2p_l83_8862fa430a_23
                value_242 = _Cell(value_241)
                value_243 = local_t2p_l102_cfdbf1cea5_237
                value_244 = _Cell(value_243)
                def value_245(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_246 = capture0._value if not capture0._state else capture0.get()
                        value_247 = _Cell(value_246)
                        value_248 = capture1._value if not capture1._state else capture1.get()
                        value_249 = _Cell(value_248)
                        return value_245(value_247, value_249)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d), (state, capture0, capture1,))
                value_250 = value_245(value_242, value_244)
                value_251 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_239, "Event.prototype", value_240, "set", value_250, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_252 = local_t2p_l101_11840e347f_230
                value_253 = value_252 + 1.0
                local_t2p_l101_11840e347f_230 = value_253
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l103_c6600a5705_253 = 0.0
        while True:
            value_255 = local_t2p_l103_c6600a5705_253
            value_256 = value_255 < 3.0
            value_257 = value_256
            if not value_257:
                break
            try:
                value_258 = local_t2p_l103_c6600a5705_253
                value_259 = value_258 == 0.0
                if value_259:
                    value_260 = "preventDefault"
                else:
                    value_261 = local_t2p_l103_c6600a5705_253
                    value_262 = value_261 == 1.0
                    if value_262:
                        value_263 = "stopPropagation"
                    else:
                        value_263 = "stopImmediatePropagation"
                    value_260 = value_263
                local_t2p_l104_7e36effbcb_263 = value_260
                value_265 = local_t2p_l94_457d2acd90_153
                value_266 = local_t2p_l104_7e36effbcb_263
                value_267 = local_t2p_l83_8862fa430a_23
                value_268 = _Cell(value_267)
                value_269 = local_t2p_l104_7e36effbcb_263
                value_270 = _Cell(value_269)
                def value_271(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_272 = capture0._value if not capture0._state else capture0.get()
                        value_273 = _Cell(value_272)
                        value_274 = capture1._value if not capture1._state else capture1.get()
                        value_275 = _Cell(value_274)
                        return value_271(value_273, value_275)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9), (state, capture0, capture1,))
                value_276 = value_271(value_268, value_270)
                value_277 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_265, "Event.prototype", value_266, "value", value_276, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_278 = local_t2p_l103_c6600a5705_253
                value_279 = value_278 + 1.0
                local_t2p_l103_c6600a5705_253 = value_279
            except _Continue:
                continue
            except _Break:
                break
        value_280 = local_t2p_l94_457d2acd90_153
        value_281 = local_t2p_l83_8862fa430a_23
        value_282 = _Cell(value_281)
        def value_283(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_284 = capture0._value if not capture0._state else capture0.get()
                value_285 = _Cell(value_284)
                return value_283(value_285)
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865), (state, capture0,))
        value_286 = value_283(value_282)
        value_287 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_280, "Event.prototype", "timeStamp", "get", value_286, True)
        value_288 = local_t2p_l94_457d2acd90_153
        value_289 = local_t2p_l83_8862fa430a_23
        value_290 = _Cell(value_289)
        def value_291(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_292 = capture0._value if not capture0._state else capture0.get()
                value_293 = _Cell(value_292)
                return value_291(value_293)
            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da), (state, capture0,))
        value_294 = value_291(value_290)
        value_295 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_288, "Event.prototype", "composedPath", "value", value_294, True)
        value_296 = local_t2p_l83_8862fa430a_23
        return value_296
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, local_t2p_l105_94afa48e74_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad"
    if not _by_value:
        local_t2p_l105_94afa48e74_0 = local_t2p_l105_94afa48e74_0._value if not local_t2p_l105_94afa48e74_0._state else local_t2p_l105_94afa48e74_0.get()
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = True
    try:
        local_t2p_l106_ce297db04e_1 = 0.0
        while True:
            value_3 = local_t2p_l106_ce297db04e_1
            value_4 = local_t2p_l105_94afa48e74_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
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
                value_13 = local_t2p_l105_94afa48e74_0
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l106_ce297db04e_1
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                value_21 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2(state, value_20, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_22 = local_t2p_l106_ce297db04e_1
                value_23 = value_22 + 1.0
                local_t2p_l106_ce297db04e_1 = value_23
            except _Continue:
                continue
            except _Break:
                break
        value_24 = None
        try:
            value_26 = local_t2p_l105_94afa48e74_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_25 = value_27
        except PortableFault as value_28:
            value_24 = value_28
            value_25 = None
        value_29 = _Vector([], 0)
        local_t2p_l107_4e12ac27c8_29 = _Cell(value_29)
        value_31 = local_t2p_l107_4e12ac27c8_29
        value_32 = value_31
        if value_24 is not None:
            raise value_24
        value_25._cell(3).value = value_32
        value_33 = None
        try:
            value_35 = local_t2p_l105_94afa48e74_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        value_38 = _WeakMap(state._heap)
        if value_33 is not None:
            raise value_33
        value_34._cell(4).value = value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
        local_t2p_l109_9cb708f1bd_1 = local_t2p_l109_9cb708f1bd_1._value if not local_t2p_l109_9cb708f1bd_1._state else local_t2p_l109_9cb708f1bd_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = True
    try:
        value_4 = local_t2p_l108_d9cd7b3475_0
        value_5 = local_t2p_l109_9cb708f1bd_1
        value_6 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = True
    try:
        value_3 = local_t2p_l112_d2555c70f0_1
        value_4 = local_t2p_l111_90fcc95819_0
        value_5 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_3, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed"
    if not _by_value:
        local_t2p_l113_2af19f2002_0 = local_t2p_l113_2af19f2002_0._value if not local_t2p_l113_2af19f2002_0._state else local_t2p_l113_2af19f2002_0.get()
        local_t2p_l114_c1b047f1d0_1 = local_t2p_l114_c1b047f1d0_1._value if not local_t2p_l114_c1b047f1d0_1._state else local_t2p_l114_c1b047f1d0_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = True
    try:
        value_3 = local_t2p_l114_c1b047f1d0_1
        value_4 = local_t2p_l113_2af19f2002_0
        value_5 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_3, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = True
    try:
        value_3 = local_t2p_l115_7d3eede67d_0
        value_4 = local_t2p_l116_1b5eaeac14_1
        value_5 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_3, value_4, True)
        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, local_t2p_l117_eddef7ff3e_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = True
    try:
        value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_2
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, local_t2p_l118_0f6ac37989_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
    try:
        value_2 = local_t2p_l118_0f6ac37989_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser AbortSignal owner is not installed", True)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, local_t2p_l126_a538c967b7_5, local_t2p_l127_ca7e0756c7_6) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = True
    try:
        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: browser AbortSignal owner is not installed", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
        local_t2p_l129_56603719a4_1 = local_t2p_l129_56603719a4_1._value if not local_t2p_l129_56603719a4_1._state else local_t2p_l129_56603719a4_1.get()
        local_t2p_l130_57da4bd172_2 = local_t2p_l130_57da4bd172_2._value if not local_t2p_l130_57da4bd172_2._state else local_t2p_l130_57da4bd172_2.get()
        local_t2p_l131_8161343142_3 = local_t2p_l131_8161343142_3._value if not local_t2p_l131_8161343142_3._state else local_t2p_l131_8161343142_3.get()
    try:
        value_5 = local_t2p_l128_3a025aedb1_0
        value_6 = local_t2p_l130_57da4bd172_2
        value_7 = local_t2p_l131_8161343142_3
        value_8 = local_t2p_l129_56603719a4_1
        value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'EventTarget': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
        local_t2p_l135_096085a258_1 = local_t2p_l135_096085a258_1._value if not local_t2p_l135_096085a258_1._state else local_t2p_l135_096085a258_1.get()
    try:
        value_4 = local_t2p_l134_a802cd0be7_0
        value_5 = local_t2p_l135_096085a258_1
        value_6 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_4, value_5, True)
        value_7 = local_t2p_l135_096085a258_1
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Failed to construct 'Event': Please use the 'new' operator, this DOM object constructor cannot be called as a function.", True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3"
    if not _by_value:
        local_t2p_l139_5521bc3a57_0 = local_t2p_l139_5521bc3a57_0._value if not local_t2p_l139_5521bc3a57_0._state else local_t2p_l139_5521bc3a57_0.get()
        local_t2p_l140_e536a2cffc_1 = local_t2p_l140_e536a2cffc_1._value if not local_t2p_l140_e536a2cffc_1._state else local_t2p_l140_e536a2cffc_1.get()
        local_t2p_l141_870182163f_2 = local_t2p_l141_870182163f_2._value if not local_t2p_l141_870182163f_2._state else local_t2p_l141_870182163f_2.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, unit_51fda80c043a, unit_a3f5c78ce292, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = True
    try:
        local_t2p_l142_7614050236_3 = "Failed to construct 'Event': "
        value_5 = local_t2p_l141_870182163f_2
        value_6 = local_t2p_l142_7614050236_3
        value_7 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_5, 1.0, value_6, True)
        value_8 = local_t2p_l141_870182163f_2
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
        value_13 = local_t2p_l142_7614050236_3
        value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_12, value_13, True)
        local_t2p_l143_6d81c35155_14 = value_14
        value_16 = local_t2p_l141_870182163f_2
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        local_t2p_l144_afba9a0f90_17 = value_17
        value_19 = local_t2p_l144_afba9a0f90_17
        value_20 = local_t2p_l142_7614050236_3
        value_21 = fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, value_19, value_20, True)
        value_22 = local_t2p_l144_afba9a0f90_17
        value_23 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_22, "bubbles", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        local_t2p_l145_0cd52f4c23_24 = value_24
        value_26 = local_t2p_l144_afba9a0f90_17
        value_27 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_26, "cancelable", True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        local_t2p_l146_e0c98ecf34_28 = value_28
        value_30 = local_t2p_l144_afba9a0f90_17
        value_31 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_30, "composed", True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        local_t2p_l147_f90dc91665_32 = value_32
        value_34 = local_t2p_l139_5521bc3a57_0
        value_35 = local_t2p_l143_6d81c35155_14
        value_36 = local_t2p_l145_0cd52f4c23_24
        value_37 = local_t2p_l146_e0c98ecf34_28
        value_38 = local_t2p_l147_f90dc91665_32
        value_39 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_34, "Event", value_35, value_36, value_37, value_38, False, True)
        local_t2p_l148_6d4368a803_39 = value_39
        value_41 = local_t2p_l148_6d4368a803_39
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
        value_44 = value_43.tag
        value_45 = value_44 == 7
        value_46 = value_45
        if value_45:
            value_47 = local_t2p_l140_e536a2cffc_1
            value_48 = value_47.tag
            value_49 = value_48 == 7
            value_46 = value_49
        if value_46:
            value_50 = None
            try:
                value_52 = local_t2p_l148_6d4368a803_39
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                if value_54.tag != 7:
                    raise PortableFault(1, None)
                value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_51 = value_56
            except PortableFault as value_57:
                value_50 = value_57
                value_51 = None
            value_58 = local_t2p_l140_e536a2cffc_1
            if value_58.tag != 7:
                raise PortableFault(1, None)
            value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
            if value_50 is not None:
                raise value_50
            value_51._cell(0).value = value_61
        else:
            pass
        value_62 = local_t2p_l148_6d4368a803_39
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[3].get() if value_63._addressed & (1 << 3) else value_63._fields[3])
        return value_64
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9"
    if not _by_value:
        local_t2p_l149_a3697c3e83_0 = local_t2p_l149_a3697c3e83_0._value if not local_t2p_l149_a3697c3e83_0._state else local_t2p_l149_a3697c3e83_0.get()
        local_t2p_l150_e87f8ce08f_1 = local_t2p_l150_e87f8ce08f_1._value if not local_t2p_l150_e87f8ce08f_1._state else local_t2p_l150_e87f8ce08f_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = True
    try:
        value_4 = local_t2p_l149_a3697c3e83_0
        value_5 = local_t2p_l150_e87f8ce08f_1
        value_6 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_4, value_5, True)
        local_t2p_l152_3241db987f_6 = value_6
        value_8 = local_t2p_l152_3241db987f_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l152_3241db987f_6
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff"
    if not _by_value:
        local_t2p_l153_32630c5be0_0 = local_t2p_l153_32630c5be0_0._value if not local_t2p_l153_32630c5be0_0._state else local_t2p_l153_32630c5be0_0.get()
        local_t2p_l154_d6377fcd0c_1 = local_t2p_l154_d6377fcd0c_1._value if not local_t2p_l154_d6377fcd0c_1._state else local_t2p_l154_d6377fcd0c_1.get()
        local_t2p_l155_a896252f35_2 = local_t2p_l155_a896252f35_2._value if not local_t2p_l155_a896252f35_2._state else local_t2p_l155_a896252f35_2.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = True
    try:
        value_5 = local_t2p_l153_32630c5be0_0
        value_6 = local_t2p_l155_a896252f35_2
        value_7 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_6, True)
        local_t2p_l157_50fb04dc1b_7 = value_7
        value_9 = local_t2p_l154_d6377fcd0c_1
        value_10 = value_9 == "type"
        if value_10:
            value_11 = local_t2p_l157_50fb04dc1b_7
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
            value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_13, True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l154_d6377fcd0c_1
        value_16 = value_15 == "target"
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l154_d6377fcd0c_1
            value_19 = value_18 == "srcElement"
            value_17 = value_19
        if value_17:
            value_20 = local_t2p_l157_50fb04dc1b_7
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[9].get() if value_21._addressed & (1 << 9) else value_21._fields[9])
            return value_22
        else:
            pass
        value_23 = local_t2p_l154_d6377fcd0c_1
        value_24 = value_23 == "currentTarget"
        if value_24:
            value_25 = local_t2p_l157_50fb04dc1b_7
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[10].get() if value_26._addressed & (1 << 10) else value_26._fields[10])
            return value_27
        else:
            pass
        value_28 = local_t2p_l154_d6377fcd0c_1
        value_29 = value_28 == "eventPhase"
        if value_29:
            value_30 = local_t2p_l157_50fb04dc1b_7
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[11].get() if value_31._addressed & (1 << 11) else value_31._fields[11])
            value_33 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_32, True)
            return value_33
        else:
            pass
        value_34 = local_t2p_l154_d6377fcd0c_1
        value_35 = value_34 == "bubbles"
        if value_35:
            value_37 = local_t2p_l157_50fb04dc1b_7
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[5].get() if value_38._addressed & (1 << 5) else value_38._fields[5])
            value_36 = value_39
        else:
            value_40 = local_t2p_l154_d6377fcd0c_1
            value_41 = value_40 == "cancelable"
            if value_41:
                value_43 = local_t2p_l157_50fb04dc1b_7
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[6].get() if value_44._addressed & (1 << 6) else value_44._fields[6])
                value_42 = value_45
            else:
                value_46 = local_t2p_l154_d6377fcd0c_1
                value_47 = value_46 == "composed"
                if value_47:
                    value_49 = local_t2p_l157_50fb04dc1b_7
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = (value_50._fields[7].get() if value_50._addressed & (1 << 7) else value_50._fields[7])
                    value_48 = value_51
                else:
                    value_52 = local_t2p_l154_d6377fcd0c_1
                    value_53 = value_52 == "defaultPrevented"
                    if value_53:
                        value_55 = local_t2p_l157_50fb04dc1b_7
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_57 = (value_56._fields[14].get() if value_56._addressed & (1 << 14) else value_56._fields[14])
                        value_54 = value_57
                    else:
                        value_58 = local_t2p_l154_d6377fcd0c_1
                        value_59 = value_58 == "cancelBubble"
                        if value_59:
                            value_61 = local_t2p_l157_50fb04dc1b_7
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61._value if not value_61._state else value_61.get()
                            value_63 = (value_62._fields[16].get() if value_62._addressed & (1 << 16) else value_62._fields[16])
                            value_60 = value_63
                        else:
                            value_64 = local_t2p_l157_50fb04dc1b_7
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64._value if not value_64._state else value_64.get()
                            value_66 = (value_65._fields[14].get() if value_65._addressed & (1 << 14) else value_65._fields[14])
                            value_67 = not (value_66)
                            value_60 = value_67
                        value_54 = value_60
                    value_48 = value_54
                value_42 = value_48
            value_36 = value_42
        value_68 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_36, True)
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_0 = local_t2p_l158_d72a5b5a82_0._value if not local_t2p_l158_d72a5b5a82_0._state else local_t2p_l158_d72a5b5a82_0.get()
        local_t2p_l159_6525af1b89_1 = local_t2p_l159_6525af1b89_1._value if not local_t2p_l159_6525af1b89_1._state else local_t2p_l159_6525af1b89_1.get()
        local_t2p_l160_dba3228c45_2 = local_t2p_l160_dba3228c45_2._value if not local_t2p_l160_dba3228c45_2._state else local_t2p_l160_dba3228c45_2.get()
        local_t2p_l161_56399994a4_3 = local_t2p_l161_56399994a4_3._value if not local_t2p_l161_56399994a4_3._state else local_t2p_l161_56399994a4_3.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = True
    try:
        value_5 = local_t2p_l158_d72a5b5a82_0
        value_6 = local_t2p_l160_dba3228c45_2
        value_7 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_6, True)
        local_t2p_l162_8080691cd2_7 = value_7
        value_9 = local_t2p_l161_56399994a4_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 == 0.0
        if value_14:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: zero-argument Event setter needs its original protocol", True)
            return value_15
        else:
            pass
        value_16 = local_t2p_l159_6525af1b89_1
        value_17 = value_16 == "cancelBubble"
        if value_17:
            value_18 = local_t2p_l161_56399994a4_3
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
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
            if value_23:
                value_24 = local_t2p_l162_8080691cd2_7
                value_25 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_24, False, True)
            else:
                pass
        else:
            value_26 = local_t2p_l161_56399994a4_3
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = 0.0
            if math.isnan(value_28):
                value_28 = 0
            elif math.isinf(value_28):
                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
            else:
                value_28 = int(value_28)
            value_29 = int(value_28) & ((1 << 64) - 1)
            if value_29 < 0 or value_29 >= len(value_27.cells):
                raise PortableFault(1, None)
            value_30 = value_27.cells[value_29]
            value_30 = value_30._value if not value_30._state else value_30.get()
            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
            value_32 = not (value_31)
            if value_32:
                value_33 = local_t2p_l162_8080691cd2_7
                value_34 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_33, True)
            else:
                pass
        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_35
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l165_e9f40e69ab_2 = local_t2p_l165_e9f40e69ab_2._value if not local_t2p_l165_e9f40e69ab_2._state else local_t2p_l165_e9f40e69ab_2.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = True
    try:
        value_5 = local_t2p_l163_2b47db7f96_0
        value_6 = local_t2p_l165_e9f40e69ab_2
        value_7 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_6, True)
        local_t2p_l167_539316a31d_7 = value_7
        value_9 = local_t2p_l164_eedf7b2887_1
        value_10 = value_9 == "preventDefault"
        if value_10:
            value_11 = local_t2p_l167_539316a31d_7
            value_12 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_11, True)
        else:
            value_13 = local_t2p_l167_539316a31d_7
            value_14 = local_t2p_l164_eedf7b2887_1
            value_15 = value_14 == "stopImmediatePropagation"
            value_16 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_13, value_15, True)
        value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, local_t2p_l170_ee05324780_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865"
    if not _by_value:
        local_t2p_l168_b0cb593167_0 = local_t2p_l168_b0cb593167_0._value if not local_t2p_l168_b0cb593167_0._state else local_t2p_l168_b0cb593167_0.get()
        local_t2p_l169_cfb1510321_1 = local_t2p_l169_cfb1510321_1._value if not local_t2p_l169_cfb1510321_1._state else local_t2p_l169_cfb1510321_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = True
    try:
        value_4 = local_t2p_l168_b0cb593167_0
        value_5 = local_t2p_l169_cfb1510321_1
        value_6 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = True
    try:
        value_4 = local_t2p_l171_a234491217_0
        value_5 = local_t2p_l172_329f1406cf_1
        value_6 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_4, value_5, True)
        local_t2p_l174_40543aba3e_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l175_9a4619eb6b_8 = _Cell(value_8)
        value_10 = local_t2p_l175_9a4619eb6b_8
        value_11 = value_10
        local_t2p_l176_e12fe5541c_11 = value_11
        local_t2p_l177_6943ff4e80_12 = 0.0
        while True:
            value_14 = local_t2p_l177_6943ff4e80_12
            value_15 = local_t2p_l174_40543aba3e_6
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[20].get() if value_16._addressed & (1 << 20) else value_16._fields[20])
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
                value_24 = local_t2p_l176_e12fe5541c_11
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l174_40543aba3e_6
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = (value_27._fields[20].get() if value_27._addressed & (1 << 20) else value_27._fields[20])
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l177_6943ff4e80_12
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
                value_34 = value_25.capacity
                try:
                    value_25.cells.append(_Cell(value_33))
                    value_35 = len(value_25.cells)
                    value_25.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                    if value_25.capacity != value_34:
                        value_25.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l177_6943ff4e80_12
                value_37 = value_36 + 1.0
                local_t2p_l177_6943ff4e80_12 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l176_e12fe5541c_11
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_38, True)
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f(state):
    "Generated function: fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
