# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_animation_state_ts_JsAnim_680018b48a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663631366536393664363137343639366636653566373337343631373436353566373437335f733461373334313665363936643631373436393666366537333566333733373332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663631366536393664363137343639366636653566373337343631373436353566373437335f733461373334313665363936643631373436393666366535663331333133393337"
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
def fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, local_t2p_l4494_71240e6960_0, local_t2p_l4495_5ec6ef4bbe_1, local_t2p_l4496_2901e6368d_2):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee = True
    with state._heap.frame(state, (local_t2p_l4494_71240e6960_0, local_t2p_l4495_5ec6ef4bbe_1, local_t2p_l4496_2901e6368d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4495_5ec6ef4bbe_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 6
                if value_6:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l4496_2901e6368d_2.get()
                            if value_7:
                                value_9 = local_t2p_l4494_71240e6960_0.get()
                                _roots.operands[-1].append(value_9)
                                if value_9 is None:
                                    raise PortableFault(1, None)
                                value_10 = value_9.get()
                                _roots.operands[-1].append(value_10)
                                value_11 = (value_10._fields[9].get() if value_10._addressed & (1 << 9) else value_10._fields[9])
                                _roots.operands[-1].append(value_11)
                                value_8 = value_11
                            else:
                                value_12 = local_t2p_l4494_71240e6960_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                                _roots.operands[-1].append(value_14)
                                value_8 = value_14
                            value_15 = local_t2p_l4495_5ec6ef4bbe_1.get()
                            _roots.operands[-1].append(value_15)
                            if value_15.tag != 6:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            _roots.operands[-1].append(value_16)
                            value_17 = state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a.get()
                            _roots.operands[-1].append(value_17)
                            if not isinstance(value_8, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_8.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                            value_18 = _roots.keep(value_8.entries.get(id(value_16)))
                            if value_18 is None:
                                value_19 = value_17
                            else:
                                value_19 = value_18[1]
                            value_20 = _roots.keep(value_19)
                            local_t2p_l4497_12761ba8cc_20 = _roots.bind(_Cell(value_20))
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l4497_12761ba8cc_20.get()
                            _roots.operands[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _roots.keep(len(value_23.cells))
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_26 != 0.0
                            if value_27:
                                try:
                                    value_28 = local_t2p_l4497_12761ba8cc_20.get()
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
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
                                    value_32 = value_29.cells[value_31].get()
                                    _roots.operands[0].append(value_32)
                                    return value_32
                                finally:
                                    _roots.heap.poll()
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_33 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_33)
                value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_33)
                _roots.operands[-1].append(value_34)
            try:
                value_35 = local_t2p_l4494_71240e6960_0.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[7].get() if value_36._addressed & (1 << 7) else value_36._fields[7])
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = 0.0
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_41 = value_38.cells[value_40].get()
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, local_t2p_l4498_8d61164019_0) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4498_8d61164019_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
            value_5 = value_4
            if not value_4:
                value_6 = local_t2p_l4498_8d61164019_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l4498_8d61164019_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
                    value_9 = value_14
                value_5 = value_9
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4498_8d61164019_0, _leaf_result))

def fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, local_t2p_l4499_868c9ade70_0) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1"
    with state._heap.frame(state, (local_t2p_l4499_868c9ade70_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4499_868c9ade70_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                if value_4:
                    value_6 = local_t2p_l4499_868c9ade70_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = (value_7._fields[9].get() if value_7._addressed & (1 << 9) else value_7._fields[9])
                    value_5 = value_8
                else:
                    value_9 = local_t2p_l4499_868c9ade70_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
                    if 1000000.0 == 0.0:
                        value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 1000000.0))
                    else:
                        value_14 = value_13 / 1000000.0
                    value_15 = local_t2p_l4499_868c9ade70_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[7].get() if value_16._addressed & (1 << 7) else value_16._fields[7])
                    value_18 = value_14 - value_17
                    value_5 = value_18
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, local_t2p_l4500_41b7cda2c6_0) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b"
    with state._heap.frame(state, (local_t2p_l4500_41b7cda2c6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4500_41b7cda2c6_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_3)
                value_5 = value_4 * 1000.0
                return value_5
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a(state, local_t2p_l4501_5b8c290d9f_0) -> str:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a"
    with state._heap.frame(state, (local_t2p_l4501_5b8c290d9f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4501_5b8c290d9f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_3)
                value_5 = _roots.keep(not (value_4))
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l4501_5b8c290d9f_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
                    value_10 = value_9 == 0.0
                    value_6 = value_10
                if value_6:
                    try:
                        return "idle"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4501_5b8c290d9f_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[11].get() if value_12._addressed & (1 << 11) else value_12._fields[11])
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l4501_5b8c290d9f_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[12].get() if value_16._addressed & (1 << 12) else value_16._fields[12])
                    value_18 = value_17 == 2.0
                    value_14 = value_18
                if value_14:
                    value_19 = "paused"
                else:
                    value_19 = "running"
                return value_19
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98(state, local_t2p_l4502_a51f6a0484_0):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98, unit_8bbb157562b1, unit_978244ecfe9e, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98 = True
    with state._heap.frame(state, (local_t2p_l4502_a51f6a0484_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4502_a51f6a0484_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_10 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                            _roots.operands[-1].append(value_10)
                            local_t2p_l4503_a6c8ffb469_10 = _roots.bind(_Cell(value_10))
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l4502_a51f6a0484_0.get()
                            _roots.operands[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = (value_13._fields[15].get() if value_13._addressed & (1 << 15) else value_13._fields[15])
                            _roots.operands[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l4503_a6c8ffb469_10.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _roots.keep(value_15.capacity)
                            try:
                                value_15.cells.append(_Cell(value_16))
                                value_18 = _roots.keep(len(value_15.cells))
                                value_15.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                                if value_15.capacity != value_17:
                                    value_15.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        with _roots.heap.statement_context:
                            value_19 = local_t2p_l4502_a51f6a0484_0.get()
                            _roots.operands[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = (value_20._fields[12].get() if value_20._addressed & (1 << 12) else value_20._fields[12])
                            value_22 = value_21 == 0.0
                            if value_22:
                                with _roots.heap.statement_context:
                                    value_23 = local_t2p_l4503_a6c8ffb469_10.get()
                                    _roots.operands[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _roots.operands[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l4502_a51f6a0484_0.get()
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                            value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                            value_34 = _Cell(value_33)
                                            value_35 = _Vector([value_34], 1)
                                            local_t2p_l4504_584e26bf86_35 = _roots.bind(_Cell(value_35))
                                        finally:
                                            _roots.heap.poll()
                                        value_37 = _roots.keep(local_t2p_l4504_584e26bf86_35)
                                        value_38 = _roots.keep(value_37)
                                    value_39 = _Cell(value_38)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_27, value_29, value_39)
                                    _roots.operands[-1].append(value_40)
                            else:
                                pass
                else:
                    pass
            try:
                value_41 = local_t2p_l4502_a51f6a0484_0.get()
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[15].get() if value_42._addressed & (1 << 15) else value_42._fields[15])
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = 0.0
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_44.cells):
                    raise PortableFault(1, None)
                value_47 = value_44.cells[value_46].get()
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6(state, local_t2p_l4505_86fbf447ed_0):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6 = True
    with state._heap.frame(state, (local_t2p_l4505_86fbf447ed_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4505_86fbf447ed_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[16].get() if value_3._addressed & (1 << 16) else value_3._fields[16])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l4505_86fbf447ed_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = (value_11._fields[16].get() if value_11._addressed & (1 << 16) else value_11._fields[16])
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(value_13.capacity)
                        try:
                            value_13.cells.append(_Cell(value_14))
                            value_16 = _roots.keep(len(value_13.cells))
                            value_13.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                            if value_13.capacity != value_15:
                                value_13.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            try:
                value_17 = local_t2p_l4505_86fbf447ed_0.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[16].get() if value_18._addressed & (1 << 16) else value_18._fields[16])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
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
                value_23 = value_20.cells[value_22].get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, local_t2p_l4506_386a0cff25_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576 = True
    with state._heap.frame(state, (local_t2p_l4506_386a0cff25_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4506_386a0cff25_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(len(value_5.cells))
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 != 0.0
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l4506_386a0cff25_0.get()
                        _roots.operands[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = (value_11._fields[15].get() if value_11._addressed & (1 << 15) else value_11._fields[15])
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _roots.keep(0.0)
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        if value_15 < 0 or value_15 >= len(value_13.cells):
                            raise PortableFault(1, None)
                        value_16 = value_13.cells[value_15].get()
                        _roots.operands[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l4506_386a0cff25_0.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                                value_27 = _Cell(value_26)
                                value_28 = _Vector([value_27], 1)
                                local_t2p_l4507_959e0b3c97_28 = _roots.bind(_Cell(value_28))
                            finally:
                                _roots.heap.poll()
                            value_30 = _roots.keep(local_t2p_l4507_959e0b3c97_28)
                            value_31 = _roots.keep(value_30)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_20, value_22, value_32)
                        _roots.operands[-1].append(value_33)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, local_t2p_l4508_ac82b47fdf_0, local_t2p_l4509_d05ed57c92_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef"
    with state._heap.frame(state, (local_t2p_l4508_ac82b47fdf_0, local_t2p_l4509_d05ed57c92_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4508_ac82b47fdf_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                value_6 = value_5 == 0.0
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _roots.keep(None)
                        try:
                            value_9 = local_t2p_l4508_ac82b47fdf_0.get()
                            _roots.operands[-1].append(value_9)
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            _roots.operands[-1].append(value_10)
                            value_8 = value_10
                        except PortableFault as value_11:
                            value_7 = value_11
                            value_8 = None
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l4510_da4322e1da_12 = _roots.bind(_Cell(value_12))
                            finally:
                                _roots.heap.poll()
                            value_14 = _roots.keep(local_t2p_l4510_da4322e1da_12)
                            value_15 = _roots.keep(value_14)
                        if value_7 is not None:
                            raise value_7
                        value_8._cell(15).value = value_15
                else:
                    pass
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l4508_ac82b47fdf_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l4509_d05ed57c92_1.get()
                if value_16 is not None:
                    raise value_16
                value_17._cell(12).value = value_21
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, local_t2p_l4511_fb9867f566_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925, unit_557cc4ea44b0, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925 = True
    with state._heap.frame(state, (local_t2p_l4511_fb9867f566_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4511_fb9867f566_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[12].get() if value_3._addressed & (1 << 12) else value_3._fields[12])
                value_5 = value_4 != 0.0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l4511_fb9867f566_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[15].get() if value_8._addressed & (1 << 15) else value_8._fields[15])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _roots.keep(len(value_10.cells))
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_13 != 0.0
                    value_6 = value_14
                value_15 = value_6
                if not value_6:
                    value_16 = local_t2p_l4511_fb9867f566_0.get()
                    _roots.operands[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = (value_17._fields[16].get() if value_17._addressed & (1 << 16) else value_17._fields[16])
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _roots.keep(len(value_19.cells))
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_22 != 0.0
                    value_15 = value_23
                if value_15:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l4511_fb9867f566_0.get()
                            _roots.operands[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                            _roots.operands[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                            _roots.operands[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("AbortError")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("The user aborted a request.")
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_31, value_32, value_33)
                            _roots.operands[-1].append(value_34)
                            local_t2p_l4512_8901e9e97c_34 = _roots.bind(_Cell(value_34))
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l4511_fb9867f566_0.get()
                            _roots.operands[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = (value_37._fields[12].get() if value_37._addressed & (1 << 12) else value_37._fields[12])
                            value_39 = value_38 != 0.0
                            value_40 = value_39
                            if value_39:
                                value_41 = local_t2p_l4511_fb9867f566_0.get()
                                _roots.operands[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = (value_42._fields[15].get() if value_42._addressed & (1 << 15) else value_42._fields[15])
                                _roots.operands[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _roots.keep(len(value_44.cells))
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                value_47 = float(value_46)
                                value_48 = value_47 != 0.0
                                value_40 = value_48
                            if value_40:
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l4511_fb9867f566_0.get()
                                    _roots.operands[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = (value_50._fields[15].get() if value_50._addressed & (1 << 15) else value_50._fields[15])
                                    _roots.operands[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _roots.keep(0.0)
                                    if math.isnan(value_53):
                                        value_53 = 0
                                    elif math.isinf(value_53):
                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                    else:
                                        value_53 = int(value_53)
                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                    if value_54 < 0 or value_54 >= len(value_52.cells):
                                        raise PortableFault(1, None)
                                    value_55 = value_52.cells[value_54].get()
                                    _roots.operands[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _roots.operands[-1].append(value_56)
                                    value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _roots.operands[-1].append(value_61)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_62 = local_t2p_l4512_8901e9e97c_34.get()
                                            value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                            value_64 = _Cell(value_63)
                                            value_65 = _Vector([value_64], 1)
                                            local_t2p_l4513_a5a22d5d4c_65 = _roots.bind(_Cell(value_65))
                                        finally:
                                            _roots.heap.poll()
                                        value_67 = _roots.keep(local_t2p_l4513_a5a22d5d4c_65)
                                        value_68 = _roots.keep(value_67)
                                    value_69 = _Cell(value_68)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_59, value_61, value_69)
                                    _roots.operands[-1].append(value_70)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_71 = local_t2p_l4511_fb9867f566_0.get()
                            _roots.operands[-1].append(value_71)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _roots.operands[-1].append(value_72)
                            value_73 = (value_72._fields[16].get() if value_72._addressed & (1 << 16) else value_72._fields[16])
                            _roots.operands[-1].append(value_73)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _roots.operands[-1].append(value_74)
                            value_75 = _roots.keep(len(value_74.cells))
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            value_77 = float(value_76)
                            value_78 = value_77 != 0.0
                            if value_78:
                                with _roots.heap.statement_context:
                                    value_79 = local_t2p_l4511_fb9867f566_0.get()
                                    _roots.operands[-1].append(value_79)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _roots.operands[-1].append(value_80)
                                    value_81 = (value_80._fields[16].get() if value_80._addressed & (1 << 16) else value_80._fields[16])
                                    _roots.operands[-1].append(value_81)
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _roots.keep(0.0)
                                    if math.isnan(value_83):
                                        value_83 = 0
                                    elif math.isinf(value_83):
                                        value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                    else:
                                        value_83 = int(value_83)
                                    value_84 = int(value_83) & ((1 << 64) - 1)
                                    if value_84 < 0 or value_84 >= len(value_82.cells):
                                        raise PortableFault(1, None)
                                    value_85 = value_82.cells[value_84].get()
                                    _roots.operands[-1].append(value_85)
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85.get()
                                    _roots.operands[-1].append(value_86)
                                    value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                                    _roots.operands[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _roots.operands[-1].append(value_89)
                                    value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _roots.operands[-1].append(value_91)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_92 = local_t2p_l4512_8901e9e97c_34.get()
                                            value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                            value_94 = _Cell(value_93)
                                            value_95 = _Vector([value_94], 1)
                                            local_t2p_l4514_187b46dc8e_95 = _roots.bind(_Cell(value_95))
                                        finally:
                                            _roots.heap.poll()
                                        value_97 = _roots.keep(local_t2p_l4514_187b46dc8e_95)
                                        value_98 = _roots.keep(value_97)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_89, value_91, value_99)
                                    _roots.operands[-1].append(value_100)
                            else:
                                pass
                else:
                    pass
            try:
                value_101 = None
                try:
                    value_103 = local_t2p_l4511_fb9867f566_0.get()
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103.get()
                    value_102 = value_104
                except PortableFault as value_105:
                    value_101 = value_105
                    value_102 = None
                if value_101 is not None:
                    raise value_101
                value_102._cell(7).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_106 = None
                try:
                    value_108 = local_t2p_l4511_fb9867f566_0.get()
                    if value_108 is None:
                        raise PortableFault(1, None)
                    value_109 = value_108.get()
                    value_107 = value_109
                except PortableFault as value_110:
                    value_106 = value_110
                    value_107 = None
                if value_106 is not None:
                    raise value_106
                value_107._cell(9).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_111 = None
                try:
                    value_113 = local_t2p_l4511_fb9867f566_0.get()
                    if value_113 is None:
                        raise PortableFault(1, None)
                    value_114 = value_113.get()
                    value_112 = value_114
                except PortableFault as value_115:
                    value_111 = value_115
                    value_112 = None
                if value_111 is not None:
                    raise value_111
                value_112._cell(8).value = False
            finally:
                _roots.heap.poll()
            try:
                value_116 = None
                try:
                    value_118 = local_t2p_l4511_fb9867f566_0.get()
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    value_117 = value_119
                except PortableFault as value_120:
                    value_116 = value_120
                    value_117 = None
                if value_116 is not None:
                    raise value_116
                value_117._cell(10).value = False
            finally:
                _roots.heap.poll()
            try:
                value_121 = None
                try:
                    value_123 = local_t2p_l4511_fb9867f566_0.get()
                    if value_123 is None:
                        raise PortableFault(1, None)
                    value_124 = value_123.get()
                    value_122 = value_124
                except PortableFault as value_125:
                    value_121 = value_125
                    value_122 = None
                if value_121 is not None:
                    raise value_121
                value_122._cell(11).value = False
            finally:
                _roots.heap.poll()
            try:
                value_126 = None
                try:
                    value_128 = local_t2p_l4511_fb9867f566_0.get()
                    if value_128 is None:
                        raise PortableFault(1, None)
                    value_129 = value_128.get()
                    value_127 = value_129
                except PortableFault as value_130:
                    value_126 = value_130
                    value_127 = None
                if value_126 is not None:
                    raise value_126
                value_127._cell(12).value = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_131 = None
                try:
                    value_133 = local_t2p_l4511_fb9867f566_0.get()
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133.get()
                    value_132 = value_134
                except PortableFault as value_135:
                    value_131 = value_135
                    value_132 = None
                if value_131 is not None:
                    raise value_131
                value_132._cell(13).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_136 = _roots.keep(None)
                try:
                    value_138 = local_t2p_l4511_fb9867f566_0.get()
                    _roots.operands[-1].append(value_138)
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    _roots.operands[-1].append(value_139)
                    value_137 = value_139
                except PortableFault as value_140:
                    value_136 = value_140
                    value_137 = None
                with _roots.heap.scope_context:
                    try:
                        value_141 = _Vector([], 0)
                        local_t2p_l4515_1f396b7a81_141 = _roots.bind(_Cell(value_141))
                    finally:
                        _roots.heap.poll()
                    value_143 = _roots.keep(local_t2p_l4515_1f396b7a81_141)
                    value_144 = _roots.keep(value_143)
                if value_136 is not None:
                    raise value_136
                value_137._cell(15).value = value_144
            with _roots.heap.statement_context:
                value_145 = _roots.keep(None)
                try:
                    value_147 = local_t2p_l4511_fb9867f566_0.get()
                    _roots.operands[-1].append(value_147)
                    if value_147 is None:
                        raise PortableFault(1, None)
                    value_148 = value_147.get()
                    _roots.operands[-1].append(value_148)
                    value_146 = value_148
                except PortableFault as value_149:
                    value_145 = value_149
                    value_146 = None
                with _roots.heap.scope_context:
                    try:
                        value_150 = _Vector([], 0)
                        local_t2p_l4516_251b3b81f4_150 = _roots.bind(_Cell(value_150))
                    finally:
                        _roots.heap.poll()
                    value_152 = _roots.keep(local_t2p_l4516_251b3b81f4_150)
                    value_153 = _roots.keep(value_152)
                if value_145 is not None:
                    raise value_145
                value_146._cell(16).value = value_153
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c(state, local_t2p_l4517_45ab38a1bf_0):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c, unit_232313f05355, unit_557cc4ea44b0, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c = True
    with state._heap.frame(state, (local_t2p_l4517_45ab38a1bf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4517_45ab38a1bf_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("DocumentTimeline")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_5, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_9, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l4518_62c946d6df_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l4518_62c946d6df_14.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                value_18 = value_17 == 6
                if value_18:
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l4518_62c946d6df_14.get()
                            if value_21.tag != 6:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_20 = value_23
                        except PortableFault as value_24:
                            value_19 = value_24
                            value_20 = None
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l4519_5a986f3b5e_25 = _roots.bind(_Cell(value_25))
                    finally:
                        _roots.heap.poll()
                    value_27 = _roots.keep(local_t2p_l4519_5a986f3b5e_25)
                    value_28 = _roots.keep(value_27)
                local_t2p_l4520_7aa8b0a0b9_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_30 = local_t2p_l4517_45ab38a1bf_0.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l4518_62c946d6df_14.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        def value_33():
                            def invoke():
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e(state)
                            def clone():
                                return value_33()
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e), (state, ))
                        value_34 = _roots.keep(value_33())
                        value_35 = local_t2p_l4520_7aa8b0a0b9_28.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(_WeakMap(state._heap))
                        value_37 = _roots.keep(_WeakMap(state._heap))
                        def value_38():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_38()
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a), (state, ))
                        value_39 = _roots.keep(value_38())
                        value_40 = local_t2p_l4520_7aa8b0a0b9_28.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        def value_42(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                return value_42(value_44)
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf), (state, capture0,))
                        value_45 = _roots.keep(value_42(value_41))
                        def value_46():
                            def invoke():
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714(state)
                            def clone():
                                return value_46()
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714), (state, ))
                        value_47 = _roots.keep(value_46())
                        def value_48():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_48()
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5), (state, ))
                        value_49 = _roots.keep(value_48())
                        value_50 = _roots.keep(Type_t2p_rt_browser_animation_state_ts_JsAnim_680018b48a(value_30, value_32, 0.0, 0.0, False, True, value_34, value_35, value_36, value_37, value_39, value_45, value_47, value_49))
                        local_t2p_l4521_65b85de87a_50 = _roots.bind(_Cell(value_50))
                    value_52 = _roots.keep(local_t2p_l4521_65b85de87a_50)
                    value_53 = _roots.keep(value_52)
                _roots.operands[0].append(value_53)
                return value_53
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, local_t2p_l4522_38adb4a76a_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e = True
    with state._heap.frame(state, (local_t2p_l4522_38adb4a76a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4522_38adb4a76a_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = value_4 <= 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l4522_38adb4a76a_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    value_10 = value_9 != 0.0
                    value_6 = value_10
                value_11 = value_6
                if not value_6:
                    value_12 = local_t2p_l4522_38adb4a76a_0.get()
                    _roots.operands[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                    if 0.0 == 0.0:
                        value_15 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_15 = 1.0 / 0.0
                    value_16 = value_14 != value_15
                    value_11 = value_16
                if value_11:
                    with _roots.heap.statement_context:
                        value_17 = _Cell("t2p: animation creation needs the qualified positive infinite timing profile")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
                        _roots.operands[-1].append(value_18)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31(state, local_t2p_l4523_58a5d498cf_0, local_t2p_l4524_47be673dc3_1, local_t2p_l4525_1d068e4d55_2, local_t2p_l4526_0baa56d533_3, local_t2p_l4527_e616fceab3_4):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31, unit_232313f05355, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_73e301235121, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31 = True
    with state._heap.frame(state, (local_t2p_l4523_58a5d498cf_0, local_t2p_l4524_47be673dc3_1, local_t2p_l4525_1d068e4d55_2, local_t2p_l4526_0baa56d533_3, local_t2p_l4527_e616fceab3_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4523_58a5d498cf_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = _Cell("t2p: animation owner is retired")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                        _roots.operands[-1].append(value_11)
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4525_1d068e4d55_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4523_58a5d498cf_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l4526_0baa56d533_3.get()
                if value_21:
                    value_22 = "CSSAnimation"
                else:
                    value_22 = "Animation"
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_20, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_26, value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_30)
                _roots.operands[-1].append(value_31)
                local_t2p_l4528_44b22341f4_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_33 = local_t2p_l4523_58a5d498cf_0.get()
                _roots.operands[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _roots.operands[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("KeyframeEffect")
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(True)
                _roots.operands[-1].append(value_40)
                value_41 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_38, value_39, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_42, value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_46)
                _roots.operands[-1].append(value_47)
                local_t2p_l4529_3eae8945df_47 = _roots.bind(_Cell(value_47))
            with _roots.heap.statement_context:
                value_49 = local_t2p_l4528_44b22341f4_31.get()
                _roots.operands[-1].append(value_49)
                value_50 = _storage._read_tag_37f69ecb266d05(value_49, _roots.operands[-1])
                value_51 = value_50 == 6
                if value_51:
                    try:
                        value_52 = None
                        try:
                            value_54 = local_t2p_l4528_44b22341f4_31.get()
                            if value_54.tag != 6:
                                raise PortableFault(1, None)
                            value_55 = value_54._read(0)
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            value_53 = value_56
                        except PortableFault as value_57:
                            value_52 = value_57
                            value_53 = None
                        if value_52 is not None:
                            raise value_52
                        value_53._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l4529_3eae8945df_47.get()
                _roots.operands[-1].append(value_58)
                value_59 = _storage._read_tag_37f69ecb266d05(value_58, _roots.operands[-1])
                value_60 = value_59 == 6
                if value_60:
                    try:
                        value_61 = None
                        try:
                            value_63 = local_t2p_l4529_3eae8945df_47.get()
                            if value_63.tag != 6:
                                raise PortableFault(1, None)
                            value_64 = value_63._read(0)
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_62 = value_65
                        except PortableFault as value_66:
                            value_61 = value_66
                            value_62 = None
                        if value_61 is not None:
                            raise value_61
                        value_62._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l4523_58a5d498cf_0.get()
                        _roots.operands[-1].append(value_67)
                        value_68 = local_t2p_l4528_44b22341f4_31.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                        _roots.operands[-1].append(value_69)
                        value_70 = local_t2p_l4529_3eae8945df_47.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = local_t2p_l4524_47be673dc3_1.get()
                        value_73 = local_t2p_l4525_1d068e4d55_2.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l4526_0baa56d533_3.get()
                        value_75 = local_t2p_l4525_1d068e4d55_2.get()
                        _roots.operands[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = (value_76._fields[7].get() if value_76._addressed & (1 << 7) else value_76._fields[7])
                        value_78 = local_t2p_l4525_1d068e4d55_2.get()
                        _roots.operands[-1].append(value_78)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _roots.operands[-1].append(value_79)
                        value_80 = (value_79._fields[7].get() if value_79._addressed & (1 << 7) else value_79._fields[7])
                        if value_80:
                            value_81 = 2.0
                        else:
                            value_81 = 1.0
                        with _roots.heap.scope_context:
                            try:
                                value_82 = _Vector([], 0)
                                local_t2p_l4530_f1d904f8d7_82 = _roots.bind(_Cell(value_82))
                            finally:
                                _roots.heap.poll()
                            value_84 = _roots.keep(local_t2p_l4530_f1d904f8d7_82)
                            value_85 = _roots.keep(value_84)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = _Vector([], 0)
                                local_t2p_l4531_c1134cdb40_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l4531_c1134cdb40_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = local_t2p_l4527_e616fceab3_4.get()
                        value_91 = _roots.keep(Type_t2p_rt_browser_animation_state_ts_JsAnim_ebd6d2bf79(value_67, value_69, value_71, value_72, value_73, value_74, False, 0.0, False, 0.0, True, value_77, value_81, False, "", value_85, value_89, value_90))
                        local_t2p_l4532_5180f175c9_91 = _roots.bind(_Cell(value_91))
                    value_93 = _roots.keep(local_t2p_l4532_5180f175c9_91)
                    value_94 = _roots.keep(value_93)
                local_t2p_l4533_9330ac4565_94 = _roots.bind(_Cell(value_94))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_96 = local_t2p_l4533_9330ac4565_94.get()
                        value_97 = _Cell(value_96)
                        value_98 = _Vector([value_97], 1)
                        local_t2p_l4534_8d6302beda_98 = _roots.bind(_Cell(value_98))
                    finally:
                        _roots.heap.poll()
                    value_100 = _roots.keep(local_t2p_l4534_8d6302beda_98)
                    value_101 = _roots.keep(value_100)
                local_t2p_l4535_51b220a02d_101 = _roots.bind(_Cell(value_101))
            with _roots.heap.statement_context:
                value_103 = local_t2p_l4528_44b22341f4_31.get()
                _roots.operands[-1].append(value_103)
                value_104 = _storage._read_tag_37f69ecb266d05(value_103, _roots.operands[-1])
                value_105 = value_104 == 6
                if value_105:
                    with _roots.heap.statement_context:
                        value_106 = local_t2p_l4523_58a5d498cf_0.get()
                        _roots.operands[-1].append(value_106)
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _roots.operands[-1].append(value_107)
                        value_108 = (value_107._fields[8].get() if value_107._addressed & (1 << 8) else value_107._fields[8])
                        _roots.operands[-1].append(value_108)
                        value_109 = local_t2p_l4528_44b22341f4_31.get()
                        _roots.operands[-1].append(value_109)
                        if value_109.tag != 6:
                            raise PortableFault(1, None)
                        value_110 = value_109._read(0)
                        _roots.operands[-1].append(value_110)
                        value_111 = local_t2p_l4535_51b220a02d_101.get()
                        _roots.operands[-1].append(value_111)
                        if not isinstance(value_108, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_108.check(state._heap, value_110, 1, "t2p: invalid weak-table handle")
                        value_108.set_entry(value_110, value_111)
                else:
                    pass
            with _roots.heap.statement_context:
                value_112 = local_t2p_l4529_3eae8945df_47.get()
                _roots.operands[-1].append(value_112)
                value_113 = _storage._read_tag_37f69ecb266d05(value_112, _roots.operands[-1])
                value_114 = value_113 == 6
                if value_114:
                    with _roots.heap.statement_context:
                        value_115 = local_t2p_l4523_58a5d498cf_0.get()
                        _roots.operands[-1].append(value_115)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _roots.operands[-1].append(value_116)
                        value_117 = (value_116._fields[9].get() if value_116._addressed & (1 << 9) else value_116._fields[9])
                        _roots.operands[-1].append(value_117)
                        value_118 = local_t2p_l4529_3eae8945df_47.get()
                        _roots.operands[-1].append(value_118)
                        if value_118.tag != 6:
                            raise PortableFault(1, None)
                        value_119 = value_118._read(0)
                        _roots.operands[-1].append(value_119)
                        value_120 = local_t2p_l4535_51b220a02d_101.get()
                        _roots.operands[-1].append(value_120)
                        if not isinstance(value_117, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_117.check(state._heap, value_119, 1, "t2p: invalid weak-table handle")
                        value_117.set_entry(value_119, value_120)
                else:
                    pass
            with _roots.heap.statement_context:
                value_121 = local_t2p_l4523_58a5d498cf_0.get()
                _roots.operands[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _roots.operands[-1].append(value_122)
                value_123 = (value_122._fields[7].get() if value_122._addressed & (1 << 7) else value_122._fields[7])
                _roots.operands[-1].append(value_123)
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123.get()
                _roots.operands[-1].append(value_124)
                value_125 = local_t2p_l4533_9330ac4565_94.get()
                _roots.operands[-1].append(value_125)
                value_126 = _roots.keep(value_124.capacity)
                try:
                    value_124.cells.append(_Cell(value_125))
                    value_127 = _roots.keep(len(value_124.cells))
                    value_124.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                    if value_124.capacity != value_126:
                        value_124.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_128 = local_t2p_l4523_58a5d498cf_0.get()
                _roots.operands[-1].append(value_128)
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128.get()
                _roots.operands[-1].append(value_129)
                value_130 = (value_129._fields[0].get() if value_129._addressed & (1 << 0) else value_129._fields[0])
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = local_t2p_l4528_44b22341f4_31.get()
                _roots.operands[-1].append(value_132)
                value_133 = _storage._copy_37f69ecb266d05(value_132, False)
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_131, value_134)
                _roots.operands[-1].append(value_135)
            try:
                value_136 = local_t2p_l4533_9330ac4565_94.get()
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0 = False
def fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, local_t2p_l4536_4307c96c5c_0, local_t2p_l4537_0c399c9e35_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0 = True
    with state._heap.frame(state, (local_t2p_l4536_4307c96c5c_0, local_t2p_l4537_0c399c9e35_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4536_4307c96c5c_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _roots.keep(not (value_5))
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l4537_0c399c9e35_1.get()
                    value_9 = local_t2p_l4537_0c399c9e35_1.get()
                    value_10 = value_8 != value_9
                    value_7 = value_10
                value_11 = value_7
                if not value_7:
                    value_12 = local_t2p_l4537_0c399c9e35_1.get()
                    value_13 = value_12 >= 9007199254740.992
                    value_11 = value_13
                value_14 = value_11
                if not value_11:
                    value_15 = local_t2p_l4537_0c399c9e35_1.get()
                    value_16 = value_15 < 0.0
                    value_14 = value_16
                value_17 = value_14
                if not value_14:
                    value_18 = local_t2p_l4536_4307c96c5c_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                    value_21 = value_20
                    if value_20:
                        value_22 = local_t2p_l4537_0c399c9e35_1.get()
                        value_23 = local_t2p_l4536_4307c96c5c_0.get()
                        _roots.operands[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                        value_26 = value_22 < value_25
                        value_21 = value_26
                    value_17 = value_21
                if value_17:
                    with _roots.heap.statement_context:
                        value_27 = _Cell("t2p: animation sample requires a live monotonic document timeline")
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                        _roots.operands[-1].append(value_28)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_29 = local_t2p_l4537_0c399c9e35_1.get()
                value_30 = value_29 * 1000.0
                local_t2p_l4538_60415644c0_30 = value_30
            finally:
                _roots.heap.poll()
            try:
                value_32 = local_t2p_l4538_60415644c0_30
                value_33 = local_t2p_l4538_60415644c0_30
                if 1.0 == 0.0:
                    value_34 = float('nan')
                else:
                    try:
                        value_34 = math.fmod(value_33, 1.0)
                    except ValueError:
                        value_34 = float('nan')
                value_35 = value_32 - value_34
                local_t2p_l4539_0c4fd4752c_35 = value_35
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_37 = local_t2p_l4538_60415644c0_30
                value_38 = local_t2p_l4539_0c4fd4752c_35
                value_39 = value_37 - value_38
                value_40 = value_39 >= 0.5
                if value_40:
                    try:
                        value_41 = local_t2p_l4539_0c4fd4752c_35
                        value_42 = value_41 + 1.0
                        local_t2p_l4539_0c4fd4752c_35 = value_42
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_43 = None
                try:
                    value_45 = local_t2p_l4536_4307c96c5c_0.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    value_44 = value_46
                except PortableFault as value_47:
                    value_43 = value_47
                    value_44 = None
                value_48 = local_t2p_l4539_0c4fd4752c_35
                if value_43 is not None:
                    raise value_43
                value_44._cell(3).value = value_48
            finally:
                _roots.heap.poll()
            try:
                value_49 = None
                try:
                    value_51 = local_t2p_l4536_4307c96c5c_0.get()
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l4539_0c4fd4752c_35
                if 1000.0 == 0.0:
                    value_55 = float('nan') if value_54 == 0.0 or math.isnan(value_54) else math.copysign(float('inf'), value_54 * math.copysign(1.0, 1000.0))
                else:
                    value_55 = value_54 / 1000.0
                if value_49 is not None:
                    raise value_49
                value_50._cell(2).value = value_55
            finally:
                _roots.heap.poll()
            try:
                value_56 = None
                try:
                    value_58 = local_t2p_l4536_4307c96c5c_0.get()
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58.get()
                    value_57 = value_59
                except PortableFault as value_60:
                    value_56 = value_60
                    value_57 = None
                if value_56 is not None:
                    raise value_56
                value_57._cell(4).value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsBrow_1f8830e46f(state, local_t2p_l4540_e4469d3fb5_0, local_t2p_l4541_818c96ec63_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_1f8830e46f"
    with state._heap.frame(state, (local_t2p_l4540_e4469d3fb5_0, local_t2p_l4541_818c96ec63_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4540_e4469d3fb5_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
            try:
                value_7 = local_t2p_l4540_e4469d3fb5_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                local_t2p_l4542_c6e8b4e3a4_9 = value_9
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4540_e4469d3fb5_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4541_818c96ec63_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_12, value_14)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4543_46b994ae61_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l4543_46b994ae61_15
                            value_18 = local_t2p_l4540_e4469d3fb5_0.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_17 < value_24
                            value_26 = value_25
                        finally:
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = local_t2p_l4540_e4469d3fb5_0.get()
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = local_t2p_l4543_46b994ae61_15
                                    value_32 = value_31
                                    if math.isnan(value_32):
                                        value_32 = 0
                                    elif math.isinf(value_32):
                                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                    else:
                                        value_32 = int(value_32)
                                    value_33 = int(value_32) & ((1 << 64) - 1)
                                    if value_33 < 0 or value_33 >= len(value_30.cells):
                                        raise PortableFault(1, None)
                                    value_34 = value_30.cells[value_33].get()
                                    local_t2p_l4544_dbb400120f_34 = _roots.bind(_Cell(value_34))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_36 = local_t2p_l4544_dbb400120f_34.get()
                                    _roots.operands[-1].append(value_36)
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    _roots.operands[-1].append(value_37)
                                    value_38 = (value_37._fields[13].get() if value_37._addressed & (1 << 13) else value_37._fields[13])
                                    if value_38:
                                        def value_39():
                                            nonlocal local_t2p_l4542_c6e8b4e3a4_9, local_t2p_l4543_46b994ae61_15
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_39()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l4544_dbb400120f_34.get()
                                    _roots.operands[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = (value_41._fields[12].get() if value_41._addressed & (1 << 12) else value_41._fields[12])
                                    value_43 = value_42 == 1.0
                                    if value_43:
                                        def value_44():
                                            nonlocal local_t2p_l4542_c6e8b4e3a4_9, local_t2p_l4543_46b994ae61_15
                                            with _roots.heap.statement_context:
                                                value_45 = _roots.keep(None)
                                                try:
                                                    value_47 = local_t2p_l4544_dbb400120f_34.get()
                                                    _roots.operands[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _roots.operands[-1].append(value_48)
                                                    value_46 = value_48
                                                except PortableFault as value_49:
                                                    value_45 = value_49
                                                    value_46 = None
                                                value_50 = local_t2p_l4540_e4469d3fb5_0.get()
                                                _roots.operands[-1].append(value_50)
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                _roots.operands[-1].append(value_51)
                                                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                                                if 1000000.0 == 0.0:
                                                    value_53 = float('nan') if value_52 == 0.0 or math.isnan(value_52) else math.copysign(float('inf'), value_52 * math.copysign(1.0, 1000000.0))
                                                else:
                                                    value_53 = value_52 / 1000000.0
                                                value_54 = local_t2p_l4544_dbb400120f_34.get()
                                                _roots.operands[-1].append(value_54)
                                                if value_54 is None:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54.get()
                                                _roots.operands[-1].append(value_55)
                                                value_56 = (value_55._fields[10].get() if value_55._addressed & (1 << 10) else value_55._fields[10])
                                                if value_56:
                                                    value_58 = local_t2p_l4544_dbb400120f_34.get()
                                                    _roots.operands[-1].append(value_58)
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _roots.operands[-1].append(value_59)
                                                    value_60 = (value_59._fields[9].get() if value_59._addressed & (1 << 9) else value_59._fields[9])
                                                    value_57 = value_60
                                                else:
                                                    value_57 = 0.0
                                                value_61 = value_53 - value_57
                                                if value_45 is not None:
                                                    raise value_45
                                                value_46._cell(7).value = value_61
                                            try:
                                                value_62 = None
                                                try:
                                                    value_64 = local_t2p_l4544_dbb400120f_34.get()
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    value_63 = value_65
                                                except PortableFault as value_66:
                                                    value_62 = value_66
                                                    value_63 = None
                                                if value_62 is not None:
                                                    raise value_62
                                                value_63._cell(8).value = True
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_67 = None
                                                try:
                                                    value_69 = local_t2p_l4544_dbb400120f_34.get()
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    value_68 = value_70
                                                except PortableFault as value_71:
                                                    value_67 = value_71
                                                    value_68 = None
                                                if value_67 is not None:
                                                    raise value_67
                                                value_68._cell(10).value = False
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_72 = None
                                                try:
                                                    value_74 = local_t2p_l4544_dbb400120f_34.get()
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    value_73 = value_75
                                                except PortableFault as value_76:
                                                    value_72 = value_76
                                                    value_73 = None
                                                if value_72 is not None:
                                                    raise value_72
                                                value_73._cell(11).value = False
                                            finally:
                                                _roots.heap.poll()
                                            try:
                                                value_77 = None
                                                try:
                                                    value_79 = local_t2p_l4544_dbb400120f_34.get()
                                                    if value_79 is None:
                                                        raise PortableFault(1, None)
                                                    value_80 = value_79.get()
                                                    value_78 = value_80
                                                except PortableFault as value_81:
                                                    value_77 = value_81
                                                    value_78 = None
                                                if value_77 is not None:
                                                    raise value_77
                                                value_78._cell(12).value = 0.0
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_82 = local_t2p_l4544_dbb400120f_34.get()
                                                _roots.operands[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _roots.operands[-1].append(value_83)
                                                value_84 = fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_83)
                                        value_44()
                                    else:
                                        def value_85():
                                            nonlocal local_t2p_l4542_c6e8b4e3a4_9, local_t2p_l4543_46b994ae61_15
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l4544_dbb400120f_34.get()
                                                _roots.operands[-1].append(value_86)
                                                if value_86 is None:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86.get()
                                                _roots.operands[-1].append(value_87)
                                                value_88 = (value_87._fields[12].get() if value_87._addressed & (1 << 12) else value_87._fields[12])
                                                value_89 = value_88 == 2.0
                                                if value_89:
                                                    with _roots.heap.statement_context:
                                                        value_90 = _roots.keep(None)
                                                        try:
                                                            value_92 = local_t2p_l4544_dbb400120f_34.get()
                                                            _roots.operands[-1].append(value_92)
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            _roots.operands[-1].append(value_93)
                                                            value_91 = value_93
                                                        except PortableFault as value_94:
                                                            value_90 = value_94
                                                            value_91 = None
                                                        value_95 = local_t2p_l4544_dbb400120f_34.get()
                                                        _roots.operands[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _roots.operands[-1].append(value_96)
                                                        value_97 = fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_96)
                                                        if value_97:
                                                            value_99 = local_t2p_l4544_dbb400120f_34.get()
                                                            _roots.operands[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _roots.operands[-1].append(value_100)
                                                            value_101 = fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_100)
                                                            value_98 = value_101
                                                        else:
                                                            value_98 = 0.0
                                                        if value_90 is not None:
                                                            raise value_90
                                                        value_91._cell(9).value = value_98
                                                    try:
                                                        value_102 = None
                                                        try:
                                                            value_104 = local_t2p_l4544_dbb400120f_34.get()
                                                            if value_104 is None:
                                                                raise PortableFault(1, None)
                                                            value_105 = value_104.get()
                                                            value_103 = value_105
                                                        except PortableFault as value_106:
                                                            value_102 = value_106
                                                            value_103 = None
                                                        if value_102 is not None:
                                                            raise value_102
                                                        value_103._cell(10).value = True
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_107 = None
                                                        try:
                                                            value_109 = local_t2p_l4544_dbb400120f_34.get()
                                                            if value_109 is None:
                                                                raise PortableFault(1, None)
                                                            value_110 = value_109.get()
                                                            value_108 = value_110
                                                        except PortableFault as value_111:
                                                            value_107 = value_111
                                                            value_108 = None
                                                        if value_107 is not None:
                                                            raise value_107
                                                        value_108._cell(8).value = False
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_112 = None
                                                        try:
                                                            value_114 = local_t2p_l4544_dbb400120f_34.get()
                                                            if value_114 is None:
                                                                raise PortableFault(1, None)
                                                            value_115 = value_114.get()
                                                            value_113 = value_115
                                                        except PortableFault as value_116:
                                                            value_112 = value_116
                                                            value_113 = None
                                                        if value_112 is not None:
                                                            raise value_112
                                                        value_113._cell(11).value = True
                                                    finally:
                                                        _roots.heap.poll()
                                                    try:
                                                        value_117 = None
                                                        try:
                                                            value_119 = local_t2p_l4544_dbb400120f_34.get()
                                                            if value_119 is None:
                                                                raise PortableFault(1, None)
                                                            value_120 = value_119.get()
                                                            value_118 = value_120
                                                        except PortableFault as value_121:
                                                            value_117 = value_121
                                                            value_118 = None
                                                        if value_117 is not None:
                                                            raise value_117
                                                        value_118._cell(12).value = 0.0
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l4544_dbb400120f_34.get()
                                                        _roots.operands[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _roots.operands[-1].append(value_123)
                                                        value_124 = fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_123)
                                                else:
                                                    pass
                                        value_85()
                                with _roots.heap.statement_context:
                                    value_125 = local_t2p_l4544_dbb400120f_34.get()
                                    _roots.operands[-1].append(value_125)
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _roots.operands[-1].append(value_126)
                                    value_127 = (value_126._fields[5].get() if value_126._addressed & (1 << 5) else value_126._fields[5])
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l4542_c6e8b4e3a4_9, local_t2p_l4543_46b994ae61_15
                                            with _roots.heap.statement_context:
                                                value_129 = local_t2p_l4540_e4469d3fb5_0.get()
                                                _roots.operands[-1].append(value_129)
                                                if value_129 is None:
                                                    raise PortableFault(1, None)
                                                value_130 = value_129.get()
                                                _roots.operands[-1].append(value_130)
                                                value_131 = (value_130._fields[13].get() if value_130._addressed & (1 << 13) else value_130._fields[13])
                                                _roots.operands[-1].append(value_131)
                                                value_132 = local_t2p_l4544_dbb400120f_34.get()
                                                _roots.operands[-1].append(value_132)
                                                value_133 = local_t2p_l4542_c6e8b4e3a4_9
                                                if value_131 is None:
                                                    raise PortableFault(1, None)
                                                value_134 = value_131.invoke(value_132, value_133)
                                        value_128()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_135 = local_t2p_l4543_46b994ae61_15
                                value_136 = value_135 + 1.0
                                local_t2p_l4543_46b994ae61_15 = value_136
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4(state, local_t2p_l4545_71001a932d_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4"
    with state._heap.frame(state, (local_t2p_l4545_71001a932d_0,)) as _roots:
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l4545_71001a932d_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(5).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    value_9 = local_t2p_l4545_71001a932d_0.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l4546_84a7710207_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l4546_84a7710207_12)
                    value_15 = _roots.keep(value_14)
                if value_7 is not None:
                    raise value_7
                value_8._cell(7).value = value_15
            with _roots.heap.statement_context:
                value_16 = _roots.keep(None)
                try:
                    value_18 = local_t2p_l4545_71001a932d_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = _roots.keep(_WeakMap(state._heap))
                if value_16 is not None:
                    raise value_16
                value_17._cell(8).value = value_21
            with _roots.heap.statement_context:
                value_22 = _roots.keep(None)
                try:
                    value_24 = local_t2p_l4545_71001a932d_0.get()
                    _roots.operands[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _roots.operands[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = _roots.keep(_WeakMap(state._heap))
                if value_22 is not None:
                    raise value_22
                value_23._cell(9).value = value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e(state) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: document animation clock is not bound")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
            try:
                return 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a(state, local_t2p_l4547_27a8baf139_0, local_t2p_l4548_213da3da23_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a = True
    with state._heap.frame(state, (local_t2p_l4547_27a8baf139_0, local_t2p_l4548_213da3da23_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: getAnimations requires original stylesheet activation")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf(state, local_t2p_l4549_5b9e5e7599_0, local_t2p_l4550_797ae360c4_1, local_t2p_l4551_617effb96f_2):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l4549_5b9e5e7599_0.get()
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4549_5b9e5e7599_0, local_t2p_l4550_797ae360c4_1, local_t2p_l4551_617effb96f_2, _leaf_result))

def fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714(state) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5 = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5(state, local_t2p_l4552_d6094fb4fa_0, local_t2p_l4553_494f0a2641_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5 = True
    with state._heap.frame(state, (local_t2p_l4552_d6094fb4fa_0, local_t2p_l4553_494f0a2641_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("t2p: CSS rendering-frame events require their original owner")
                _roots.operands[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
                _roots.operands[-1].append(value_4)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308(state):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45810_ac2ff5c9a4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45810_ac2ff5c9a4_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_t2p_u7_f74e013a0b(state):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_u7_f74e013a0b"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
