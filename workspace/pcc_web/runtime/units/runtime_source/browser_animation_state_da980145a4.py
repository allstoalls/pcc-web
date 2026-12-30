# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_animation_state_ts_JsAnim_680018b48a(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f616e696d6174696f6e5f73746174655f7473_s4a73416e696d6174696f6e735f373732"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_timeline_94d192b3a3(self):
        return self._cell(1)

    @property
    def _slot_time_336074805f(self):
        return self._cell(2)

    @property
    def _slot_microseconds_0cd3872150(self):
        return self._cell(3)

    @property
    def _slot_sampled_7a665072dc(self):
        return self._cell(4)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(5)

    @property
    def _slot_clock_d8198efa36(self):
        return self._cell(6)

    @property
    def _slot_rows_bc51e9e65d(self):
        return self._cell(7)

    @property
    def _slot_objects_e4cd302972(self):
        return self._cell(8)

    @property
    def _slot_effects_888ad3a8bb(self):
        return self._cell(9)

    @property
    def _slot_synchronize_2823580ca7(self):
        return self._cell(10)

    @property
    def _slot_select_b1a36d25d9(self):
        return self._cell(11)

    @property
    def _slot_beforeFrame_7279de3909(self):
        return self._cell(12)

    @property
    def _slot_cssFrame_9fc87c4acb(self):
        return self._cell(13)

class Type_t2p_rt_browser_animation_state_ts_JsAnim_ebd6d2bf79(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f616e696d6174696f6e5f73746174655f7473_s4a73416e696d6174696f6e5f31313937"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_effect_dcb576426a(self):
        return self._cell(2)

    @property
    def _slot_node_545ea53846(self):
        return self._cell(3)

    @property
    def _slot_spec_d4f02eaafd(self):
        return self._cell(4)

    @property
    def _slot_css_36e64f19f5(self):
        return self._cell(5)

    @property
    def _slot_retiredCss_841feece63(self):
        return self._cell(6)

    @property
    def _slot_start_cced28c6dc(self):
        return self._cell(7)

    @property
    def _slot_hasStart_16872d1cc4(self):
        return self._cell(8)

    @property
    def _slot_hold_e8b22d83b4(self):
        return self._cell(9)

    @property
    def _slot_hasHold_c390127f3a(self):
        return self._cell(10)

    @property
    def _slot_paused_a7a9dc5bcf(self):
        return self._cell(11)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(12)

    @property
    def _slot_cancelled_8b47045eb7(self):
        return self._cell(13)

    @property
    def _slot_id_a56145270c(self):
        return self._cell(14)

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(15)

    @property
    def _slot_finished_05343e9845(self):
        return self._cell(16)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(17)

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee = True
    try:
        value_4 = local_t2p_l2_2f5406a576_1
        value_5 = value_4.tag
        value_6 = value_5 == 7
        if value_6:
            value_7 = local_t2p_l3_4724bf89c3_2
            if value_7:
                value_9 = local_t2p_l1_135d58562b_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_11 = (value_10._fields[9].get() if value_10._addressed & (1 << 9) else value_10._fields[9])
                value_8 = value_11
            else:
                value_12 = local_t2p_l1_135d58562b_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                value_8 = value_14
            value_15 = local_t2p_l2_2f5406a576_1
            if value_15.tag != 7:
                raise PortableFault(1, None)
            value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
            value_17 = state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a
            value_17 = value_17._value if not value_17._state else value_17.get()
            if not isinstance(value_8, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_8.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
            value_18 = value_8.entries.get(id(value_16))
            if value_18 is None:
                value_19 = value_17
            else:
                value_19 = value_18[1]
            value_20 = value_19
            local_t2p_l4_683efe3e44_20 = value_20
            value_22 = local_t2p_l4_683efe3e44_20
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = len(value_23.cells)
            value_25 = int(value_24) & ((1 << 64) - 1)
            value_26 = float(value_25)
            value_27 = value_26 != 0.0
            if value_27:
                value_28 = local_t2p_l4_683efe3e44_20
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
                return value_32
            else:
                pass
        else:
            pass
        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Illegal invocation", True)
        value_34 = local_t2p_l1_135d58562b_0
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[7].get() if value_35._addressed & (1 << 7) else value_35._fields[7])
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = 0.0
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 64) - 1)
        if value_39 < 0 or value_39 >= len(value_37.cells):
            raise PortableFault(1, None)
        value_40 = value_37.cells[value_39]
        value_40 = value_40._value if not value_40._state else value_40.get()
        return value_40
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, local_t2p_l5_b0cb50bf84_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    _leaf_result = None
    value_2 = local_t2p_l5_b0cb50bf84_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
    value_5 = value_4
    if not value_4:
        value_6 = local_t2p_l5_b0cb50bf84_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l5_b0cb50bf84_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
            value_9 = value_14
        value_5 = value_9
    _leaf_result = value_5
    return _leaf_result

def fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, local_t2p_l6_67104717c4_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    try:
        value_2 = local_t2p_l6_67104717c4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
        if value_4:
            value_6 = local_t2p_l6_67104717c4_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[9].get() if value_7._addressed & (1 << 9) else value_7._fields[9])
            value_5 = value_8
        else:
            value_9 = local_t2p_l6_67104717c4_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
            if 1000000.0 == 0.0:
                value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 1000000.0))
            else:
                value_14 = value_13 / 1000000.0
            value_15 = local_t2p_l6_67104717c4_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[7].get() if value_16._addressed & (1 << 7) else value_16._fields[7])
            value_18 = value_14 - value_17
            value_5 = value_18
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, local_t2p_l7_cf2c831fd4_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    try:
        value_2 = local_t2p_l7_cf2c831fd4_0
        value_3 = fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_2, True)
        value_4 = value_3 * 1000.0
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a(state, local_t2p_l8_73d7c64049_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
    try:
        value_2 = local_t2p_l8_73d7c64049_0
        value_3 = fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l8_73d7c64049_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[12].get() if value_7._addressed & (1 << 12) else value_7._fields[12])
            value_9 = value_8 == 0.0
            value_5 = value_9
        if value_5:
            return "idle"
        else:
            pass
        value_10 = local_t2p_l8_73d7c64049_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[11].get() if value_11._addressed & (1 << 11) else value_11._fields[11])
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l8_73d7c64049_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[12].get() if value_15._addressed & (1 << 12) else value_15._fields[12])
            value_17 = value_16 == 2.0
            value_13 = value_17
        if value_13:
            value_18 = "paused"
        else:
            value_18 = "running"
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98(state, local_t2p_l9_48b1474cb7_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98, unit_276a81d31fb4, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98 = True
    try:
        value_2 = local_t2p_l9_48b1474cb7_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
            local_t2p_l10_bfb1783f2d_10 = value_10
            value_12 = local_t2p_l9_48b1474cb7_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[15].get() if value_13._addressed & (1 << 15) else value_13._fields[15])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = local_t2p_l10_bfb1783f2d_10
            value_17 = value_15.capacity
            try:
                value_15.cells.append(_Cell(value_16))
                value_18 = len(value_15.cells)
                value_15.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                if value_15.capacity != value_17:
                    value_15.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_19 = local_t2p_l9_48b1474cb7_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[12].get() if value_20._addressed & (1 << 12) else value_20._fields[12])
            value_22 = value_21 == 0.0
            if value_22:
                value_23 = local_t2p_l10_bfb1783f2d_10
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_27 = local_t2p_l9_48b1474cb7_0
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                value_30 = _Cell(value_29)
                value_31 = _Vector([value_30], 1)
                local_t2p_l11_3de17e38ad_31 = _Cell(value_31)
                value_33 = local_t2p_l11_3de17e38ad_31
                value_34 = value_33
                value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_26, value_34, True)
            else:
                pass
        else:
            pass
        value_36 = local_t2p_l9_48b1474cb7_0
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[15].get() if value_37._addressed & (1 << 15) else value_37._fields[15])
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = 0.0
        if math.isnan(value_40):
            value_40 = 0
        elif math.isinf(value_40):
            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
        else:
            value_40 = int(value_40)
        value_41 = int(value_40) & ((1 << 64) - 1)
        if value_41 < 0 or value_41 >= len(value_39.cells):
            raise PortableFault(1, None)
        value_42 = value_39.cells[value_41]
        value_42 = value_42._value if not value_42._state else value_42.get()
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6(state, local_t2p_l12_ce5cecb714_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6, unit_276a81d31fb4
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6 = True
    try:
        value_2 = local_t2p_l12_ce5cecb714_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[16].get() if value_3._addressed & (1 << 16) else value_3._fields[16])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = local_t2p_l12_ce5cecb714_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[16].get() if value_11._addressed & (1 << 16) else value_11._fields[16])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
            value_15 = value_13.capacity
            try:
                value_13.cells.append(_Cell(value_14))
                value_16 = len(value_13.cells)
                value_13.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                if value_13.capacity != value_15:
                    value_13.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_17 = local_t2p_l12_ce5cecb714_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[16].get() if value_18._addressed & (1 << 16) else value_18._fields[16])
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
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, local_t2p_l13_7c5e0b83ce_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576 = True
    try:
        value_2 = local_t2p_l13_7c5e0b83ce_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 != 0.0
        if value_9:
            value_10 = local_t2p_l13_7c5e0b83ce_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[15].get() if value_11._addressed & (1 << 15) else value_11._fields[15])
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
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_20 = local_t2p_l13_7c5e0b83ce_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l14_1e0578a88a_24 = _Cell(value_24)
            value_26 = local_t2p_l14_1e0578a88a_24
            value_27 = value_26
            value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_18, value_19, value_27, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    try:
        value_3 = local_t2p_l15_c11a0aeb31_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
        value_6 = value_5 == 0.0
        if value_6:
            value_7 = None
            try:
                value_9 = local_t2p_l15_c11a0aeb31_0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9._value if not value_9._state else value_9.get()
                value_8 = value_10
            except PortableFault as value_11:
                value_7 = value_11
                value_8 = None
            value_12 = _Vector([], 0)
            local_t2p_l17_abcbcd630c_12 = _Cell(value_12)
            value_14 = local_t2p_l17_abcbcd630c_12
            value_15 = value_14
            if value_7 is not None:
                raise value_7
            value_8._cell(15).value = value_15
        else:
            pass
        value_16 = None
        try:
            value_18 = local_t2p_l15_c11a0aeb31_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = local_t2p_l16_0ee134e0ea_1
        if value_16 is not None:
            raise value_16
        value_17._cell(12).value = value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, local_t2p_l18_8601e4b9fd_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925"
    if not _by_value:
        local_t2p_l18_8601e4b9fd_0 = local_t2p_l18_8601e4b9fd_0._value if not local_t2p_l18_8601e4b9fd_0._state else local_t2p_l18_8601e4b9fd_0.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925, unit_557cc4ea44b0, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925 = True
    try:
        value_2 = local_t2p_l18_8601e4b9fd_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[12].get() if value_3._addressed & (1 << 12) else value_3._fields[12])
        value_5 = value_4 != 0.0
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l18_8601e4b9fd_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[15].get() if value_8._addressed & (1 << 15) else value_8._fields[15])
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_13 != 0.0
            value_6 = value_14
        value_15 = value_6
        if not value_6:
            value_16 = local_t2p_l18_8601e4b9fd_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[16].get() if value_17._addressed & (1 << 16) else value_17._fields[16])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_22 != 0.0
            value_15 = value_23
        if value_15:
            value_24 = local_t2p_l18_8601e4b9fd_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_30, "AbortError", "The user aborted a request.", True)
            local_t2p_l19_4c1a73dcb3_31 = value_31
            value_33 = local_t2p_l18_8601e4b9fd_0
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[12].get() if value_34._addressed & (1 << 12) else value_34._fields[12])
            value_36 = value_35 != 0.0
            value_37 = value_36
            if value_36:
                value_38 = local_t2p_l18_8601e4b9fd_0
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[15].get() if value_39._addressed & (1 << 15) else value_39._fields[15])
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = len(value_41.cells)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = float(value_43)
                value_45 = value_44 != 0.0
                value_37 = value_45
            if value_37:
                value_46 = local_t2p_l18_8601e4b9fd_0
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46._value if not value_46._state else value_46.get()
                value_48 = (value_47._fields[15].get() if value_47._addressed & (1 << 15) else value_47._fields[15])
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
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_56 = local_t2p_l19_4c1a73dcb3_31
                value_57 = _Cell(value_56)
                value_58 = _Vector([value_57], 1)
                local_t2p_l20_414de710bd_58 = _Cell(value_58)
                value_60 = local_t2p_l20_414de710bd_58
                value_61 = value_60
                value_62 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_54, value_55, value_61, True)
            else:
                pass
            value_63 = local_t2p_l18_8601e4b9fd_0
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[16].get() if value_64._addressed & (1 << 16) else value_64._fields[16])
            if value_65 is None:
                raise PortableFault(1, None)
            value_66 = value_65._value if not value_65._state else value_65.get()
            value_67 = len(value_66.cells)
            value_68 = int(value_67) & ((1 << 64) - 1)
            value_69 = float(value_68)
            value_70 = value_69 != 0.0
            if value_70:
                value_71 = local_t2p_l18_8601e4b9fd_0
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = (value_72._fields[16].get() if value_72._addressed & (1 << 16) else value_72._fields[16])
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73._value if not value_73._state else value_73.get()
                value_75 = 0.0
                if math.isnan(value_75):
                    value_75 = 0
                elif math.isinf(value_75):
                    value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                else:
                    value_75 = int(value_75)
                value_76 = int(value_75) & ((1 << 64) - 1)
                if value_76 < 0 or value_76 >= len(value_74.cells):
                    raise PortableFault(1, None)
                value_77 = value_74.cells[value_76]
                value_77 = value_77._value if not value_77._state else value_77.get()
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_81 = local_t2p_l19_4c1a73dcb3_31
                value_82 = _Cell(value_81)
                value_83 = _Vector([value_82], 1)
                local_t2p_l21_5df930dc86_83 = _Cell(value_83)
                value_85 = local_t2p_l21_5df930dc86_83
                value_86 = value_85
                value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_79, value_80, value_86, True)
            else:
                pass
        else:
            pass
        value_88 = None
        try:
            value_90 = local_t2p_l18_8601e4b9fd_0
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_89 = value_91
        except PortableFault as value_92:
            value_88 = value_92
            value_89 = None
        if value_88 is not None:
            raise value_88
        value_89._cell(7).value = 0.0
        value_93 = None
        try:
            value_95 = local_t2p_l18_8601e4b9fd_0
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_94 = value_96
        except PortableFault as value_97:
            value_93 = value_97
            value_94 = None
        if value_93 is not None:
            raise value_93
        value_94._cell(9).value = 0.0
        value_98 = None
        try:
            value_100 = local_t2p_l18_8601e4b9fd_0
            if value_100 is None:
                raise PortableFault(1, None)
            value_101 = value_100._value if not value_100._state else value_100.get()
            value_99 = value_101
        except PortableFault as value_102:
            value_98 = value_102
            value_99 = None
        if value_98 is not None:
            raise value_98
        value_99._cell(8).value = False
        value_103 = None
        try:
            value_105 = local_t2p_l18_8601e4b9fd_0
            if value_105 is None:
                raise PortableFault(1, None)
            value_106 = value_105._value if not value_105._state else value_105.get()
            value_104 = value_106
        except PortableFault as value_107:
            value_103 = value_107
            value_104 = None
        if value_103 is not None:
            raise value_103
        value_104._cell(10).value = False
        value_108 = None
        try:
            value_110 = local_t2p_l18_8601e4b9fd_0
            if value_110 is None:
                raise PortableFault(1, None)
            value_111 = value_110._value if not value_110._state else value_110.get()
            value_109 = value_111
        except PortableFault as value_112:
            value_108 = value_112
            value_109 = None
        if value_108 is not None:
            raise value_108
        value_109._cell(11).value = False
        value_113 = None
        try:
            value_115 = local_t2p_l18_8601e4b9fd_0
            if value_115 is None:
                raise PortableFault(1, None)
            value_116 = value_115._value if not value_115._state else value_115.get()
            value_114 = value_116
        except PortableFault as value_117:
            value_113 = value_117
            value_114 = None
        if value_113 is not None:
            raise value_113
        value_114._cell(12).value = 0.0
        value_118 = None
        try:
            value_120 = local_t2p_l18_8601e4b9fd_0
            if value_120 is None:
                raise PortableFault(1, None)
            value_121 = value_120._value if not value_120._state else value_120.get()
            value_119 = value_121
        except PortableFault as value_122:
            value_118 = value_122
            value_119 = None
        if value_118 is not None:
            raise value_118
        value_119._cell(13).value = True
        value_123 = None
        try:
            value_125 = local_t2p_l18_8601e4b9fd_0
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_124 = value_126
        except PortableFault as value_127:
            value_123 = value_127
            value_124 = None
        value_128 = _Vector([], 0)
        local_t2p_l22_ac72df1520_128 = _Cell(value_128)
        value_130 = local_t2p_l22_ac72df1520_128
        value_131 = value_130
        if value_123 is not None:
            raise value_123
        value_124._cell(15).value = value_131
        value_132 = None
        try:
            value_134 = local_t2p_l18_8601e4b9fd_0
            if value_134 is None:
                raise PortableFault(1, None)
            value_135 = value_134._value if not value_134._state else value_134.get()
            value_133 = value_135
        except PortableFault as value_136:
            value_132 = value_136
            value_133 = None
        value_137 = _Vector([], 0)
        local_t2p_l23_70c7383ef8_137 = _Cell(value_137)
        value_139 = local_t2p_l23_70c7383ef8_137
        value_140 = value_139
        if value_132 is not None:
            raise value_132
        value_133._cell(16).value = value_140
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c(state, local_t2p_l24_80c640f929_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c = True
    try:
        value_2 = local_t2p_l24_80c640f929_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_4, "DocumentTimeline", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_7, True)
        local_t2p_l25_e68f9c066f_8 = value_8
        value_10 = local_t2p_l25_e68f9c066f_8
        value_11 = value_10.tag
        value_12 = value_11 == 7
        if value_12:
            value_13 = None
            try:
                value_15 = local_t2p_l25_e68f9c066f_8
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_14 = value_17
            except PortableFault as value_18:
                value_13 = value_18
                value_14 = None
            if value_13 is not None:
                raise value_13
            value_14._cell(10).value = True
        else:
            pass
        value_19 = _Vector([], 0)
        local_t2p_l26_3953cfda15_19 = _Cell(value_19)
        value_21 = local_t2p_l26_3953cfda15_19
        value_22 = value_21
        local_t2p_l27_bbe1d21ecf_22 = value_22
        value_24 = local_t2p_l24_80c640f929_0
        value_25 = local_t2p_l25_e68f9c066f_8
        def value_26():
            def invoke():
                return fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e(state)
            def clone():
                return value_26()
            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e), (state, ))
        value_27 = value_26()
        value_28 = local_t2p_l27_bbe1d21ecf_22
        value_29 = _WeakMap(state._heap)
        value_30 = _WeakMap(state._heap)
        def value_31():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_31()
            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a), (state, ))
        value_32 = value_31()
        value_33 = local_t2p_l27_bbe1d21ecf_22
        value_34 = _Cell(value_33)
        def value_35(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _Cell(value_36)
                return value_35(value_37)
            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf), (state, capture0,))
        value_38 = value_35(value_34)
        def value_39():
            def invoke():
                return fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714(state)
            def clone():
                return value_39()
            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714), (state, ))
        value_40 = value_39()
        def value_41():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_41()
            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5), (state, ))
        value_42 = value_41()
        value_43 = Type_t2p_rt_browser_animation_state_ts_JsAnim_680018b48a(value_24, value_25, 0.0, 0.0, False, True, value_27, value_28, value_29, value_30, value_32, value_38, value_40, value_42)
        local_t2p_l28_fa5f01525c_43 = _Cell(value_43)
        value_45 = local_t2p_l28_fa5f01525c_43
        value_46 = value_45
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, local_t2p_l29_4c5d1997b2_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e"
    if not _by_value:
        local_t2p_l29_4c5d1997b2_0 = local_t2p_l29_4c5d1997b2_0._value if not local_t2p_l29_4c5d1997b2_0._state else local_t2p_l29_4c5d1997b2_0.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e = True
    try:
        value_2 = local_t2p_l29_4c5d1997b2_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = value_4 <= 0.0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l29_4c5d1997b2_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
            value_10 = value_9 != 0.0
            value_6 = value_10
        value_11 = value_6
        if not value_6:
            value_12 = local_t2p_l29_4c5d1997b2_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
            if 0.0 == 0.0:
                value_15 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_15 = 1.0 / 0.0
            value_16 = value_14 != value_15
            value_11 = value_16
        if value_11:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: animation creation needs the qualified positive infinite timing profile", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3, local_t2p_l34_ff37ecc8ca_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
        local_t2p_l32_adacdc6612_2 = local_t2p_l32_adacdc6612_2._value if not local_t2p_l32_adacdc6612_2._state else local_t2p_l32_adacdc6612_2.get()
        local_t2p_l33_2273933e52_3 = local_t2p_l33_2273933e52_3._value if not local_t2p_l33_2273933e52_3._state else local_t2p_l33_2273933e52_3.get()
        local_t2p_l34_ff37ecc8ca_4 = local_t2p_l34_ff37ecc8ca_4._value if not local_t2p_l34_ff37ecc8ca_4._state else local_t2p_l34_ff37ecc8ca_4.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31 = True
    try:
        value_6 = local_t2p_l30_f4b3324412_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
        value_9 = not (value_8)
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: animation owner is retired", True)
        else:
            pass
        value_11 = local_t2p_l32_adacdc6612_2
        value_12 = fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, value_11, True)
        value_13 = local_t2p_l30_f4b3324412_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = local_t2p_l33_2273933e52_3
        if value_18:
            value_19 = "CSSAnimation"
        else:
            value_19 = "Animation"
        value_20 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_17, value_19, True, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_20, value_21, True)
        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_22, True)
        local_t2p_l35_b2aa569bbd_23 = value_23
        value_25 = local_t2p_l30_f4b3324412_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
        value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_29, "KeyframeEffect", True, True)
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_30, value_31, True)
        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_32, True)
        local_t2p_l36_817f2a98e4_33 = value_33
        value_35 = local_t2p_l35_b2aa569bbd_23
        value_36 = value_35.tag
        value_37 = value_36 == 7
        if value_37:
            value_38 = None
            try:
                value_40 = local_t2p_l35_b2aa569bbd_23
                if value_40.tag != 7:
                    raise PortableFault(1, None)
                value_41 = (value_40._payload[0] if type(value_40._payload) is tuple else value_40._payload[0].get())
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_39 = value_42
            except PortableFault as value_43:
                value_38 = value_43
                value_39 = None
            if value_38 is not None:
                raise value_38
            value_39._cell(10).value = True
        else:
            pass
        value_44 = local_t2p_l36_817f2a98e4_33
        value_45 = value_44.tag
        value_46 = value_45 == 7
        if value_46:
            value_47 = None
            try:
                value_49 = local_t2p_l36_817f2a98e4_33
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_48 = value_51
            except PortableFault as value_52:
                value_47 = value_52
                value_48 = None
            if value_47 is not None:
                raise value_47
            value_48._cell(10).value = True
        else:
            pass
        value_53 = local_t2p_l30_f4b3324412_0
        value_54 = local_t2p_l35_b2aa569bbd_23
        value_55 = local_t2p_l36_817f2a98e4_33
        value_56 = local_t2p_l31_c45a39a612_1
        value_57 = local_t2p_l32_adacdc6612_2
        value_58 = local_t2p_l33_2273933e52_3
        value_59 = local_t2p_l32_adacdc6612_2
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
        value_62 = local_t2p_l32_adacdc6612_2
        if value_62 is None:
            raise PortableFault(1, None)
        value_63 = value_62._value if not value_62._state else value_62.get()
        value_64 = (value_63._fields[7].get() if value_63._addressed & (1 << 7) else value_63._fields[7])
        if value_64:
            value_65 = 2.0
        else:
            value_65 = 1.0
        value_66 = _Vector([], 0)
        local_t2p_l37_91a9f6584d_66 = _Cell(value_66)
        value_68 = local_t2p_l37_91a9f6584d_66
        value_69 = value_68
        value_70 = _Vector([], 0)
        local_t2p_l38_1ba6fabe56_70 = _Cell(value_70)
        value_72 = local_t2p_l38_1ba6fabe56_70
        value_73 = value_72
        value_74 = local_t2p_l34_ff37ecc8ca_4
        value_75 = Type_t2p_rt_browser_animation_state_ts_JsAnim_ebd6d2bf79(value_53, value_54, value_55, value_56, value_57, value_58, False, 0.0, False, 0.0, True, value_61, value_65, False, "", value_69, value_73, value_74)
        local_t2p_l39_f5e4bdac94_75 = _Cell(value_75)
        value_77 = local_t2p_l39_f5e4bdac94_75
        value_78 = value_77
        local_t2p_l40_8779ef86a9_78 = value_78
        value_80 = local_t2p_l40_8779ef86a9_78
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l41_2e65edf862_82 = _Cell(value_82)
        value_84 = local_t2p_l41_2e65edf862_82
        value_85 = value_84
        local_t2p_l42_cf6373f4d7_85 = value_85
        value_87 = local_t2p_l35_b2aa569bbd_23
        value_88 = value_87.tag
        value_89 = value_88 == 7
        if value_89:
            value_90 = local_t2p_l30_f4b3324412_0
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_92 = (value_91._fields[8].get() if value_91._addressed & (1 << 8) else value_91._fields[8])
            value_93 = local_t2p_l35_b2aa569bbd_23
            if value_93.tag != 7:
                raise PortableFault(1, None)
            value_94 = (value_93._payload[0] if type(value_93._payload) is tuple else value_93._payload[0].get())
            value_95 = local_t2p_l42_cf6373f4d7_85
            if not isinstance(value_92, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_92.check(state._heap, value_94, 1, "t2p: invalid weak-table handle")
            value_92.set_entry(value_94, value_95)
        else:
            pass
        value_96 = local_t2p_l36_817f2a98e4_33
        value_97 = value_96.tag
        value_98 = value_97 == 7
        if value_98:
            value_99 = local_t2p_l30_f4b3324412_0
            if value_99 is None:
                raise PortableFault(1, None)
            value_100 = value_99._value if not value_99._state else value_99.get()
            value_101 = (value_100._fields[9].get() if value_100._addressed & (1 << 9) else value_100._fields[9])
            value_102 = local_t2p_l36_817f2a98e4_33
            if value_102.tag != 7:
                raise PortableFault(1, None)
            value_103 = (value_102._payload[0] if type(value_102._payload) is tuple else value_102._payload[0].get())
            value_104 = local_t2p_l42_cf6373f4d7_85
            if not isinstance(value_101, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_101.check(state._heap, value_103, 1, "t2p: invalid weak-table handle")
            value_101.set_entry(value_103, value_104)
        else:
            pass
        value_105 = local_t2p_l30_f4b3324412_0
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = (value_106._fields[7].get() if value_106._addressed & (1 << 7) else value_106._fields[7])
        if value_107 is None:
            raise PortableFault(1, None)
        value_108 = value_107._value if not value_107._state else value_107.get()
        value_109 = local_t2p_l40_8779ef86a9_78
        value_110 = value_108.capacity
        try:
            value_108.cells.append(_Cell(value_109))
            value_111 = len(value_108.cells)
            value_108.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
            if value_108.capacity != value_110:
                value_108.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_112 = local_t2p_l30_f4b3324412_0
        if value_112 is None:
            raise PortableFault(1, None)
        value_113 = value_112._value if not value_112._state else value_112.get()
        value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
        value_115 = local_t2p_l35_b2aa569bbd_23
        value_116 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_114, value_115, True)
        value_117 = local_t2p_l40_8779ef86a9_78
        return value_117
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0 = False
def fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0 = True
    try:
        value_3 = local_t2p_l43_afdf41e8b9_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
        value_6 = not (value_5)
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l44_98e87f3811_1
            value_9 = local_t2p_l44_98e87f3811_1
            value_10 = value_8 != value_9
            value_7 = value_10
        value_11 = value_7
        if not value_7:
            value_12 = local_t2p_l44_98e87f3811_1
            value_13 = value_12 >= 9007199254740.992
            value_11 = value_13
        value_14 = value_11
        if not value_11:
            value_15 = local_t2p_l44_98e87f3811_1
            value_16 = value_15 < 0.0
            value_14 = value_16
        value_17 = value_14
        if not value_14:
            value_18 = local_t2p_l43_afdf41e8b9_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
            value_21 = value_20
            if value_20:
                value_22 = local_t2p_l44_98e87f3811_1
                value_23 = local_t2p_l43_afdf41e8b9_0
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = value_22 < value_25
                value_21 = value_26
            value_17 = value_21
        if value_17:
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: animation sample requires a live monotonic document timeline", True)
            return None
        else:
            pass
        value_28 = local_t2p_l44_98e87f3811_1
        value_29 = value_28 * 1000.0
        local_t2p_l45_43479e4ff3_29 = value_29
        value_31 = local_t2p_l45_43479e4ff3_29
        value_32 = local_t2p_l45_43479e4ff3_29
        if 1.0 == 0.0:
            value_33 = float('nan')
        else:
            try:
                value_33 = math.fmod(value_32, 1.0)
            except ValueError:
                value_33 = float('nan')
        value_34 = value_31 - value_33
        local_t2p_l46_1d7e83e9bb_34 = value_34
        value_36 = local_t2p_l45_43479e4ff3_29
        value_37 = local_t2p_l46_1d7e83e9bb_34
        value_38 = value_36 - value_37
        value_39 = value_38 >= 0.5
        if value_39:
            value_40 = local_t2p_l46_1d7e83e9bb_34
            value_41 = value_40 + 1.0
            local_t2p_l46_1d7e83e9bb_34 = value_41
        else:
            pass
        value_42 = None
        try:
            value_44 = local_t2p_l43_afdf41e8b9_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_43 = value_45
        except PortableFault as value_46:
            value_42 = value_46
            value_43 = None
        value_47 = local_t2p_l46_1d7e83e9bb_34
        if value_42 is not None:
            raise value_42
        value_43._cell(3).value = value_47
        value_48 = None
        try:
            value_50 = local_t2p_l43_afdf41e8b9_0
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_49 = value_51
        except PortableFault as value_52:
            value_48 = value_52
            value_49 = None
        value_53 = local_t2p_l46_1d7e83e9bb_34
        if 1000.0 == 0.0:
            value_54 = float('nan') if value_53 == 0.0 or math.isnan(value_53) else math.copysign(float('inf'), value_53 * math.copysign(1.0, 1000.0))
        else:
            value_54 = value_53 / 1000.0
        if value_48 is not None:
            raise value_48
        value_49._cell(2).value = value_54
        value_55 = None
        try:
            value_57 = local_t2p_l43_afdf41e8b9_0
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_56 = value_58
        except PortableFault as value_59:
            value_55 = value_59
            value_56 = None
        if value_55 is not None:
            raise value_55
        value_56._cell(4).value = True
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsBrow_1f8830e46f(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_1f8830e46f"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
    try:
        value_3 = local_t2p_l47_e24738c294_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5.invoke()
        value_7 = local_t2p_l47_e24738c294_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
        local_t2p_l49_dfa465f779_9 = value_9
        value_11 = local_t2p_l47_e24738c294_0
        value_12 = local_t2p_l48_6e13c3f6c3_1
        value_13 = fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_11, value_12, True)
        local_t2p_l50_a93244f920_13 = 0.0
        while True:
            value_15 = local_t2p_l50_a93244f920_13
            value_16 = local_t2p_l47_e24738c294_0
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_15 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l47_e24738c294_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l50_a93244f920_13
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31]
                value_32 = value_32._value if not value_32._state else value_32.get()
                local_t2p_l51_495981ac44_32 = value_32
                value_34 = local_t2p_l51_495981ac44_32
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[13].get() if value_35._addressed & (1 << 13) else value_35._fields[13])
                if value_36:
                    raise _Continue()
                else:
                    pass
                value_37 = local_t2p_l51_495981ac44_32
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[12].get() if value_38._addressed & (1 << 12) else value_38._fields[12])
                value_40 = value_39 == 1.0
                if value_40:
                    value_41 = None
                    try:
                        value_43 = local_t2p_l51_495981ac44_32
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_42 = value_44
                    except PortableFault as value_45:
                        value_41 = value_45
                        value_42 = None
                    value_46 = local_t2p_l47_e24738c294_0
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                    if 1000000.0 == 0.0:
                        value_49 = float('nan') if value_48 == 0.0 or math.isnan(value_48) else math.copysign(float('inf'), value_48 * math.copysign(1.0, 1000000.0))
                    else:
                        value_49 = value_48 / 1000000.0
                    value_50 = local_t2p_l51_495981ac44_32
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = (value_51._fields[10].get() if value_51._addressed & (1 << 10) else value_51._fields[10])
                    if value_52:
                        value_54 = local_t2p_l51_495981ac44_32
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = (value_55._fields[9].get() if value_55._addressed & (1 << 9) else value_55._fields[9])
                        value_53 = value_56
                    else:
                        value_53 = 0.0
                    value_57 = value_49 - value_53
                    if value_41 is not None:
                        raise value_41
                    value_42._cell(7).value = value_57
                    value_58 = None
                    try:
                        value_60 = local_t2p_l51_495981ac44_32
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_59 = value_61
                    except PortableFault as value_62:
                        value_58 = value_62
                        value_59 = None
                    if value_58 is not None:
                        raise value_58
                    value_59._cell(8).value = True
                    value_63 = None
                    try:
                        value_65 = local_t2p_l51_495981ac44_32
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65._value if not value_65._state else value_65.get()
                        value_64 = value_66
                    except PortableFault as value_67:
                        value_63 = value_67
                        value_64 = None
                    if value_63 is not None:
                        raise value_63
                    value_64._cell(10).value = False
                    value_68 = None
                    try:
                        value_70 = local_t2p_l51_495981ac44_32
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70._value if not value_70._state else value_70.get()
                        value_69 = value_71
                    except PortableFault as value_72:
                        value_68 = value_72
                        value_69 = None
                    if value_68 is not None:
                        raise value_68
                    value_69._cell(11).value = False
                    value_73 = None
                    try:
                        value_75 = local_t2p_l51_495981ac44_32
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_74 = value_76
                    except PortableFault as value_77:
                        value_73 = value_77
                        value_74 = None
                    if value_73 is not None:
                        raise value_73
                    value_74._cell(12).value = 0.0
                    value_78 = local_t2p_l51_495981ac44_32
                    value_79 = fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_78, True)
                else:
                    value_80 = local_t2p_l51_495981ac44_32
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_82 = (value_81._fields[12].get() if value_81._addressed & (1 << 12) else value_81._fields[12])
                    value_83 = value_82 == 2.0
                    if value_83:
                        value_84 = None
                        try:
                            value_86 = local_t2p_l51_495981ac44_32
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86._value if not value_86._state else value_86.get()
                            value_85 = value_87
                        except PortableFault as value_88:
                            value_84 = value_88
                            value_85 = None
                        value_89 = local_t2p_l51_495981ac44_32
                        value_90 = fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_89, True)
                        if value_90:
                            value_92 = local_t2p_l51_495981ac44_32
                            value_93 = fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_92, True)
                            value_91 = value_93
                        else:
                            value_91 = 0.0
                        if value_84 is not None:
                            raise value_84
                        value_85._cell(9).value = value_91
                        value_94 = None
                        try:
                            value_96 = local_t2p_l51_495981ac44_32
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96._value if not value_96._state else value_96.get()
                            value_95 = value_97
                        except PortableFault as value_98:
                            value_94 = value_98
                            value_95 = None
                        if value_94 is not None:
                            raise value_94
                        value_95._cell(10).value = True
                        value_99 = None
                        try:
                            value_101 = local_t2p_l51_495981ac44_32
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101._value if not value_101._state else value_101.get()
                            value_100 = value_102
                        except PortableFault as value_103:
                            value_99 = value_103
                            value_100 = None
                        if value_99 is not None:
                            raise value_99
                        value_100._cell(8).value = False
                        value_104 = None
                        try:
                            value_106 = local_t2p_l51_495981ac44_32
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106._value if not value_106._state else value_106.get()
                            value_105 = value_107
                        except PortableFault as value_108:
                            value_104 = value_108
                            value_105 = None
                        if value_104 is not None:
                            raise value_104
                        value_105._cell(11).value = True
                        value_109 = None
                        try:
                            value_111 = local_t2p_l51_495981ac44_32
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111._value if not value_111._state else value_111.get()
                            value_110 = value_112
                        except PortableFault as value_113:
                            value_109 = value_113
                            value_110 = None
                        if value_109 is not None:
                            raise value_109
                        value_110._cell(12).value = 0.0
                        value_114 = local_t2p_l51_495981ac44_32
                        value_115 = fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_114, True)
                    else:
                        pass
                value_116 = local_t2p_l51_495981ac44_32
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116._value if not value_116._state else value_116.get()
                value_118 = (value_117._fields[5].get() if value_117._addressed & (1 << 5) else value_117._fields[5])
                if value_118:
                    value_119 = local_t2p_l47_e24738c294_0
                    if value_119 is None:
                        raise PortableFault(1, None)
                    value_120 = value_119._value if not value_119._state else value_119.get()
                    value_121 = (value_120._fields[13].get() if value_120._addressed & (1 << 13) else value_120._fields[13])
                    value_122 = local_t2p_l51_495981ac44_32
                    value_123 = local_t2p_l49_dfa465f779_9
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_124 = value_121.invoke(value_122, value_123)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_125 = local_t2p_l50_a93244f920_13
                value_126 = value_125 + 1.0
                local_t2p_l50_a93244f920_13 = value_126
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4(state, local_t2p_l52_4223434bf1_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l52_4223434bf1_0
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
            value_9 = local_t2p_l52_4223434bf1_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = _Vector([], 0)
        local_t2p_l53_5fc9cb59f5_12 = _Cell(value_12)
        value_14 = local_t2p_l53_5fc9cb59f5_12
        value_15 = value_14
        if value_7 is not None:
            raise value_7
        value_8._cell(7).value = value_15
        value_16 = None
        try:
            value_18 = local_t2p_l52_4223434bf1_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        value_21 = _WeakMap(state._heap)
        if value_16 is not None:
            raise value_16
        value_17._cell(8).value = value_21
        value_22 = None
        try:
            value_24 = local_t2p_l52_4223434bf1_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_23 = value_25
        except PortableFault as value_26:
            value_22 = value_26
            value_23 = None
        value_27 = _WeakMap(state._heap)
        if value_22 is not None:
            raise value_22
        value_23._cell(9).value = value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e(state) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document animation clock is not bound", True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: getAnimations requires original stylesheet activation", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
    _leaf_result = None
    value_4 = local_t2p_l56_3eec12e389_0
    _leaf_result = value_4
    return _leaf_result

def fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714(state) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5 = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5 = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: CSS rendering-frame events require their original owner", True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308(state):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
