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
def fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee(state, local_t2p_l6525_022a7509bd_0, local_t2p_l6526_2564d25af2_1, local_t2p_l6527_aeb4457e06_2):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6ef228f4ee = True
    with state._heap.frame(state, (local_t2p_l6525_022a7509bd_0, local_t2p_l6526_2564d25af2_1, local_t2p_l6527_aeb4457e06_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6526_2564d25af2_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_7 = local_t2p_l6527_aeb4457e06_2.get()
                            if value_7:
                                value_9 = local_t2p_l6525_022a7509bd_0.get()
                                _stmt_stack[-1].append(value_9)
                                if value_9 is None:
                                    raise PortableFault(1, None)
                                value_10 = value_9.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = (value_10._fields[9].get() if value_10._addressed & (1 << 9) else value_10._fields[9])
                                _stmt_stack[-1].append(value_11)
                                value_8 = value_11
                            else:
                                value_12 = local_t2p_l6525_022a7509bd_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                                _stmt_stack[-1].append(value_14)
                                value_8 = value_14
                            value_15 = local_t2p_l6526_2564d25af2_1.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15.tag != 7:
                                raise PortableFault(1, None)
                            value_16 = value_15._read(0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a.get()
                            _stmt_stack[-1].append(value_17)
                            if not isinstance(value_8, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_8.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                            value_18 = _roots.keep(value_8.entries.get(id(value_16)))
                            if value_18 is None:
                                value_19 = value_17
                            else:
                                value_19 = value_18[1]
                            value_20 = _roots.keep(value_19)
                            local_t2p_l6528_02c99c3619_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l6528_02c99c3619_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l6528_02c99c3619_20
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_26 != 0.0
                            if value_27:
                                try:
                                    value_28 = local_t2p_l6528_02c99c3619_20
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
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = local_t2p_l6525_022a7509bd_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, local_t2p_l6529_7dc311a21f_0) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l6529_7dc311a21f_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
            value_5 = value_4
            if not value_4:
                value_6 = local_t2p_l6529_7dc311a21f_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l6529_7dc311a21f_0.get()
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
            state._heap.poll((state, local_t2p_l6529_7dc311a21f_0, _leaf_result))

def fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, local_t2p_l6530_789115355d_0) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1"
    with state._heap.frame(state, (local_t2p_l6530_789115355d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6530_789115355d_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
                if value_4:
                    value_6 = local_t2p_l6530_789115355d_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[9].get() if value_7._addressed & (1 << 9) else value_7._fields[9])
                    value_5 = value_8
                else:
                    value_9 = local_t2p_l6530_789115355d_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
                    if 1000000.0 == 0.0:
                        value_14 = float('nan') if value_13 == 0.0 or math.isnan(value_13) else math.copysign(float('inf'), value_13 * math.copysign(1.0, 1000000.0))
                    else:
                        value_14 = value_13 / 1000000.0
                    value_15 = local_t2p_l6530_789115355d_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[7].get() if value_16._addressed & (1 << 7) else value_16._fields[7])
                    value_18 = value_14 - value_17
                    value_5 = value_18
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b(state, local_t2p_l6531_24bcb27197_0) -> float:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_a1ca0f458b"
    with state._heap.frame(state, (local_t2p_l6531_24bcb27197_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6531_24bcb27197_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_animation_state_ts_jsAnim_5574f2ccb1(state, value_3)
                value_5 = value_4 * 1000.0
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a(state, local_t2p_l6532_5973bf3aed_0) -> str:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_ab1e7bd56a"
    with state._heap.frame(state, (local_t2p_l6532_5973bf3aed_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6532_5973bf3aed_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l6532_5973bf3aed_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[12].get() if value_8._addressed & (1 << 12) else value_8._fields[12])
                    value_10 = value_9 == 0.0
                    value_6 = value_10
                if value_6:
                    try:
                        return "idle"
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6532_5973bf3aed_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[11].get() if value_12._addressed & (1 << 11) else value_12._fields[11])
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l6532_5973bf3aed_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[12].get() if value_16._addressed & (1 << 12) else value_16._fields[12])
                    value_18 = value_17 == 2.0
                    value_14 = value_18
                if value_14:
                    value_19 = "paused"
                else:
                    value_19 = "running"
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98(state, local_t2p_l6533_872977be08_0):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98, unit_276a81d31fb4, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_50c9d3fe98 = True
    with state._heap.frame(state, (local_t2p_l6533_872977be08_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6533_872977be08_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                            _stmt_stack[-1].append(value_10)
                            local_t2p_l6534_6010908fc6_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l6534_6010908fc6_10)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l6533_872977be08_0.get()
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = (value_13._fields[15].get() if value_13._addressed & (1 << 15) else value_13._fields[15])
                            _stmt_stack[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l6534_6010908fc6_10
                            value_17 = value_15.capacity
                            try:
                                value_15.cells.append(_Cell(value_16))
                                value_18 = len(value_15.cells)
                                value_15.capacity = value_17 if value_18 <= value_17 else max(value_18, max(1, value_17 * 2))
                                if value_15.capacity != value_17:
                                    value_15.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l6533_872977be08_0.get()
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[12].get() if value_20._addressed & (1 << 12) else value_20._fields[12])
                            value_22 = value_21 == 0.0
                            if value_22:
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l6534_6010908fc6_10
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l6533_872977be08_0.get()
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                                            value_34 = _Cell(value_33)
                                            value_35 = _Vector([value_34], 1)
                                            local_t2p_l6535_b0e6977acf_35 = _roots.bind(_Cell(value_35))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_37 = _roots.keep(local_t2p_l6535_b0e6977acf_35)
                                        value_38 = value_37
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_27, value_29, value_39)
                                    _stmt_stack[-1].append(value_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l6533_872977be08_0.get()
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
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6(state, local_t2p_l6536_e4d082f582_0):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6, unit_276a81d31fb4
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_8a648f75a6 = True
    with state._heap.frame(state, (local_t2p_l6536_e4d082f582_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6536_e4d082f582_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[16].get() if value_3._addressed & (1 << 16) else value_3._fields[16])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6536_e4d082f582_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = (value_11._fields[16].get() if value_11._addressed & (1 << 16) else value_11._fields[16])
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                        _stmt_stack[-1].append(value_14)
                        value_15 = value_13.capacity
                        try:
                            value_13.cells.append(_Cell(value_14))
                            value_16 = len(value_13.cells)
                            value_13.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                            if value_13.capacity != value_15:
                                value_13.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l6536_e4d082f582_0.get()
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
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, local_t2p_l6537_5bdf853459_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576 = True
    with state._heap.frame(state, (local_t2p_l6537_5bdf853459_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6537_5bdf853459_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[15].get() if value_3._addressed & (1 << 15) else value_3._fields[15])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 != 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6537_5bdf853459_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = (value_11._fields[15].get() if value_11._addressed & (1 << 15) else value_11._fields[15])
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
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
                        value_16 = value_13.cells[value_15].get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l6537_5bdf853459_0.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                value_27 = _Cell(value_26)
                                value_28 = _Vector([value_27], 1)
                                local_t2p_l6538_798d019a84_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l6538_798d019a84_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_20, value_22, value_32)
                        _stmt_stack[-1].append(value_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef(state, local_t2p_l6539_507c36c799_0, local_t2p_l6540_5fca83cdcb_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_44d815a9ef"
    with state._heap.frame(state, (local_t2p_l6539_507c36c799_0, local_t2p_l6540_5fca83cdcb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6539_507c36c799_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                value_6 = value_5 == 0.0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = None
                        try:
                            value_9 = local_t2p_l6539_507c36c799_0.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            _stmt_stack[-1].append(value_10)
                            value_8 = value_10
                        except PortableFault as value_11:
                            value_7 = value_11
                            value_8 = None
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l6541_f30035942f_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l6541_f30035942f_12)
                            value_15 = value_14
                        if value_7 is not None:
                            raise value_7
                        value_8._cell(15).value = value_15
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l6539_507c36c799_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l6540_5fca83cdcb_1.get()
                if value_16 is not None:
                    raise value_16
                value_17._cell(12).value = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, local_t2p_l6542_f77df8c19f_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925, unit_557cc4ea44b0, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925 = True
    with state._heap.frame(state, (local_t2p_l6542_f77df8c19f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6542_f77df8c19f_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[12].get() if value_3._addressed & (1 << 12) else value_3._fields[12])
                value_5 = value_4 != 0.0
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l6542_f77df8c19f_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[15].get() if value_8._addressed & (1 << 15) else value_8._fields[15])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = len(value_10.cells)
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_13 != 0.0
                    value_6 = value_14
                value_15 = value_6
                if not value_6:
                    value_16 = local_t2p_l6542_f77df8c19f_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[16].get() if value_17._addressed & (1 << 16) else value_17._fields[16])
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = len(value_19.cells)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_22 != 0.0
                    value_15 = value_23
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l6542_f77df8c19f_0.get()
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                            _stmt_stack[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                            _stmt_stack[-1].append(value_28)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("AbortError")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("The user aborted a request.")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_31, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            local_t2p_l6543_df3091c911_34 = value_34
                            _roots.scopes[-1].append(local_t2p_l6543_df3091c911_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l6542_f77df8c19f_0.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = (value_37._fields[12].get() if value_37._addressed & (1 << 12) else value_37._fields[12])
                            value_39 = value_38 != 0.0
                            value_40 = value_39
                            if value_39:
                                value_41 = local_t2p_l6542_f77df8c19f_0.get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = (value_42._fields[15].get() if value_42._addressed & (1 << 15) else value_42._fields[15])
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = len(value_44.cells)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                value_47 = float(value_46)
                                value_48 = value_47 != 0.0
                                value_40 = value_48
                            if value_40:
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l6542_f77df8c19f_0.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[15].get() if value_50._addressed & (1 << 15) else value_50._fields[15])
                                    _stmt_stack[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = 0.0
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
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = (value_56._fields[2].get() if value_56._addressed & (1 << 2) else value_56._fields[2])
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_62 = local_t2p_l6543_df3091c911_34
                                            value_63 = _storage._copy_722c8d56560652(value_62, False)
                                            value_64 = _Cell(value_63)
                                            value_65 = _Vector([value_64], 1)
                                            local_t2p_l6544_dfd4a1af93_65 = _roots.bind(_Cell(value_65))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_67 = _roots.keep(local_t2p_l6544_dfd4a1af93_65)
                                        value_68 = value_67
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_59, value_61, value_69)
                                    _stmt_stack[-1].append(value_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l6542_f77df8c19f_0.get()
                            _stmt_stack[-1].append(value_71)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = (value_72._fields[16].get() if value_72._addressed & (1 << 16) else value_72._fields[16])
                            _stmt_stack[-1].append(value_73)
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = len(value_74.cells)
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            value_77 = float(value_76)
                            value_78 = value_77 != 0.0
                            if value_78:
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l6542_f77df8c19f_0.get()
                                    _stmt_stack[-1].append(value_79)
                                    if value_79 is None:
                                        raise PortableFault(1, None)
                                    value_80 = value_79.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = (value_80._fields[16].get() if value_80._addressed & (1 << 16) else value_80._fields[16])
                                    _stmt_stack[-1].append(value_81)
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = 0.0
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
                                    _stmt_stack[-1].append(value_85)
                                    if value_85 is None:
                                        raise PortableFault(1, None)
                                    value_86 = value_85.get()
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_92 = local_t2p_l6543_df3091c911_34
                                            value_93 = _storage._copy_722c8d56560652(value_92, False)
                                            value_94 = _Cell(value_93)
                                            value_95 = _Vector([value_94], 1)
                                            local_t2p_l6545_1549f38f03_95 = _roots.bind(_Cell(value_95))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_97 = _roots.keep(local_t2p_l6545_1549f38f03_95)
                                        value_98 = value_97
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_89, value_91, value_99)
                                    _stmt_stack[-1].append(value_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_101 = None
                try:
                    value_103 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_106 = None
                try:
                    value_108 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_111 = None
                try:
                    value_113 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_116 = None
                try:
                    value_118 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_121 = None
                try:
                    value_123 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_126 = None
                try:
                    value_128 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_131 = None
                try:
                    value_133 = local_t2p_l6542_f77df8c19f_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = None
                try:
                    value_138 = local_t2p_l6542_f77df8c19f_0.get()
                    _stmt_stack[-1].append(value_138)
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138.get()
                    _stmt_stack[-1].append(value_139)
                    value_137 = value_139
                except PortableFault as value_140:
                    value_136 = value_140
                    value_137 = None
                with _roots.heap.scope_context:
                    try:
                        value_141 = _Vector([], 0)
                        local_t2p_l6546_0fff4ba5ef_141 = _roots.bind(_Cell(value_141))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_143 = _roots.keep(local_t2p_l6546_0fff4ba5ef_141)
                    value_144 = value_143
                if value_136 is not None:
                    raise value_136
                value_137._cell(15).value = value_144
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = None
                try:
                    value_147 = local_t2p_l6542_f77df8c19f_0.get()
                    _stmt_stack[-1].append(value_147)
                    if value_147 is None:
                        raise PortableFault(1, None)
                    value_148 = value_147.get()
                    _stmt_stack[-1].append(value_148)
                    value_146 = value_148
                except PortableFault as value_149:
                    value_145 = value_149
                    value_146 = None
                with _roots.heap.scope_context:
                    try:
                        value_150 = _Vector([], 0)
                        local_t2p_l6547_dcf185c969_150 = _roots.bind(_Cell(value_150))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_152 = _roots.keep(local_t2p_l6547_dcf185c969_150)
                    value_153 = value_152
                if value_145 is not None:
                    raise value_145
                value_146._cell(16).value = value_153
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c(state, local_t2p_l6548_0fc2d80c01_0):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_6c5336e72c = True
    with state._heap.frame(state, (local_t2p_l6548_0fc2d80c01_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6548_0fc2d80c01_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("DocumentTimeline")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l6549_aabfbf58b1_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6549_aabfbf58b1_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l6549_aabfbf58b1_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 7
                if value_18:
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l6549_aabfbf58b1_14
                            if value_21.tag != 7:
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
                        value_20._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l6550_07eaf84b60_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l6550_07eaf84b60_25)
                    value_28 = value_27
                local_t2p_l6551_cf90a2f975_28 = value_28
                _roots.scopes[-1].append(local_t2p_l6551_cf90a2f975_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l6548_0fc2d80c01_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l6549_aabfbf58b1_14
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        def value_33():
                            def invoke():
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e(state)
                            def clone():
                                return value_33()
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_093c19345e), (state, ))
                        value_34 = _roots.keep(value_33())
                        value_35 = local_t2p_l6551_cf90a2f975_28
                        value_36 = _roots.keep(_WeakMap(state._heap))
                        value_37 = _roots.keep(_WeakMap(state._heap))
                        def value_38():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_38()
                            return _Function(fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a), (state, ))
                        value_39 = _roots.keep(value_38())
                        value_40 = local_t2p_l6551_cf90a2f975_28
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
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
                        local_t2p_l6552_8b57377e91_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l6552_8b57377e91_50)
                    value_53 = value_52
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, local_t2p_l6553_c129766ba8_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e = True
    with state._heap.frame(state, (local_t2p_l6553_c129766ba8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6553_c129766ba8_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = value_4 <= 0.0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l6553_c129766ba8_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    value_10 = value_9 != 0.0
                    value_6 = value_10
                value_11 = value_6
                if not value_6:
                    value_12 = local_t2p_l6553_c129766ba8_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                    if 0.0 == 0.0:
                        value_15 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                    else:
                        value_15 = 1.0 / 0.0
                    value_16 = value_14 != value_15
                    value_11 = value_16
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: animation creation needs the qualified positive infinite timing profile")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
                        _stmt_stack[-1].append(value_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31 = False
def fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31(state, local_t2p_l6554_9caa5209d9_0, local_t2p_l6555_2fdfd50c84_1, local_t2p_l6556_6c877bd7cc_2, local_t2p_l6557_a729e496ff_3, local_t2p_l6558_09499a7dc4_4):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31 = True
    with state._heap.frame(state, (local_t2p_l6554_9caa5209d9_0, local_t2p_l6555_2fdfd50c84_1, local_t2p_l6556_6c877bd7cc_2, local_t2p_l6557_a729e496ff_3, local_t2p_l6558_09499a7dc4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6554_9caa5209d9_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: animation owner is retired")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l6556_6c877bd7cc_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l6554_9caa5209d9_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6557_a729e496ff_3.get()
                if value_21:
                    value_22 = "CSSAnimation"
                else:
                    value_22 = "Animation"
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_20, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l6559_bf3118e9d6_31 = value_31
                _roots.scopes[-1].append(local_t2p_l6559_bf3118e9d6_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l6554_9caa5209d9_0.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("KeyframeEffect")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_42, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l6560_a4404a44bf_47 = value_47
                _roots.scopes[-1].append(local_t2p_l6560_a4404a44bf_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l6559_bf3118e9d6_31
                value_50 = _storage._read_tag_722c8d56560652(value_49, _roots.operands[-1])
                value_51 = value_50 == 7
                if value_51:
                    try:
                        value_52 = None
                        try:
                            value_54 = local_t2p_l6559_bf3118e9d6_31
                            if value_54.tag != 7:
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
                        value_53._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l6560_a4404a44bf_47
                value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                value_60 = value_59 == 7
                if value_60:
                    try:
                        value_61 = None
                        try:
                            value_63 = local_t2p_l6560_a4404a44bf_47
                            if value_63.tag != 7:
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
                        value_62._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l6554_9caa5209d9_0.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l6559_bf3118e9d6_31
                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l6560_a4404a44bf_47
                        value_71 = _storage._copy_722c8d56560652(value_70, False)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l6555_2fdfd50c84_1.get()
                        value_73 = local_t2p_l6556_6c877bd7cc_2.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l6557_a729e496ff_3.get()
                        value_75 = local_t2p_l6556_6c877bd7cc_2.get()
                        _stmt_stack[-1].append(value_75)
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = (value_76._fields[7].get() if value_76._addressed & (1 << 7) else value_76._fields[7])
                        value_78 = local_t2p_l6556_6c877bd7cc_2.get()
                        _stmt_stack[-1].append(value_78)
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = (value_79._fields[7].get() if value_79._addressed & (1 << 7) else value_79._fields[7])
                        if value_80:
                            value_81 = 2.0
                        else:
                            value_81 = 1.0
                        with _roots.heap.scope_context:
                            try:
                                value_82 = _Vector([], 0)
                                local_t2p_l6561_8540b43738_82 = _roots.bind(_Cell(value_82))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_84 = _roots.keep(local_t2p_l6561_8540b43738_82)
                            value_85 = value_84
                        with _roots.heap.scope_context:
                            try:
                                value_86 = _Vector([], 0)
                                local_t2p_l6562_21faeeacf8_86 = _roots.bind(_Cell(value_86))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l6562_21faeeacf8_86)
                            value_89 = value_88
                        value_90 = local_t2p_l6558_09499a7dc4_4.get()
                        value_91 = _roots.keep(Type_t2p_rt_browser_animation_state_ts_JsAnim_ebd6d2bf79(value_67, value_69, value_71, value_72, value_73, value_74, False, 0.0, False, 0.0, True, value_77, value_81, False, "", value_85, value_89, value_90))
                        local_t2p_l6563_25b9b16e88_91 = _roots.bind(_Cell(value_91))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_93 = _roots.keep(local_t2p_l6563_25b9b16e88_91)
                    value_94 = value_93
                local_t2p_l6564_95eff74d71_94 = value_94
                _roots.scopes[-1].append(local_t2p_l6564_95eff74d71_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_96 = local_t2p_l6564_95eff74d71_94
                        value_97 = _Cell(value_96)
                        value_98 = _Vector([value_97], 1)
                        local_t2p_l6565_6888ebfed5_98 = _roots.bind(_Cell(value_98))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = _roots.keep(local_t2p_l6565_6888ebfed5_98)
                    value_101 = value_100
                local_t2p_l6566_5b81dd0497_101 = value_101
                _roots.scopes[-1].append(local_t2p_l6566_5b81dd0497_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l6559_bf3118e9d6_31
                value_104 = _storage._read_tag_722c8d56560652(value_103, _roots.operands[-1])
                value_105 = value_104 == 7
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l6554_9caa5209d9_0.get()
                        _stmt_stack[-1].append(value_106)
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = (value_107._fields[8].get() if value_107._addressed & (1 << 8) else value_107._fields[8])
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l6559_bf3118e9d6_31
                        if value_109.tag != 7:
                            raise PortableFault(1, None)
                        value_110 = value_109._read(0)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l6566_5b81dd0497_101
                        if not isinstance(value_108, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_108.check(state._heap, value_110, 1, "t2p: invalid weak-table handle")
                        value_108.set_entry(value_110, value_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l6560_a4404a44bf_47
                value_113 = _storage._read_tag_722c8d56560652(value_112, _roots.operands[-1])
                value_114 = value_113 == 7
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l6554_9caa5209d9_0.get()
                        _stmt_stack[-1].append(value_115)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = (value_116._fields[9].get() if value_116._addressed & (1 << 9) else value_116._fields[9])
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l6560_a4404a44bf_47
                        if value_118.tag != 7:
                            raise PortableFault(1, None)
                        value_119 = value_118._read(0)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l6566_5b81dd0497_101
                        if not isinstance(value_117, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_117.check(state._heap, value_119, 1, "t2p: invalid weak-table handle")
                        value_117.set_entry(value_119, value_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_121 = local_t2p_l6554_9caa5209d9_0.get()
                _stmt_stack[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _stmt_stack[-1].append(value_122)
                value_123 = (value_122._fields[7].get() if value_122._addressed & (1 << 7) else value_122._fields[7])
                _stmt_stack[-1].append(value_123)
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123.get()
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l6564_95eff74d71_94
                value_126 = value_124.capacity
                try:
                    value_124.cells.append(_Cell(value_125))
                    value_127 = len(value_124.cells)
                    value_124.capacity = value_126 if value_127 <= value_126 else max(value_127, max(1, value_126 * 2))
                    if value_124.capacity != value_126:
                        value_124.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l6554_9caa5209d9_0.get()
                _stmt_stack[-1].append(value_128)
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128.get()
                _stmt_stack[-1].append(value_129)
                value_130 = (value_129._fields[0].get() if value_129._addressed & (1 << 0) else value_129._fields[0])
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l6559_bf3118e9d6_31
                value_133 = _storage._copy_722c8d56560652(value_132, False)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_131, value_134)
                _stmt_stack[-1].append(value_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_136 = local_t2p_l6564_95eff74d71_94
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0 = False
def fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, local_t2p_l6567_6e3162f63c_0, local_t2p_l6568_319934f613_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0"
    global _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0 = True
    with state._heap.frame(state, (local_t2p_l6567_6e3162f63c_0, local_t2p_l6568_319934f613_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6567_6e3162f63c_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = not (value_5)
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l6568_319934f613_1.get()
                    value_9 = local_t2p_l6568_319934f613_1.get()
                    value_10 = value_8 != value_9
                    value_7 = value_10
                value_11 = value_7
                if not value_7:
                    value_12 = local_t2p_l6568_319934f613_1.get()
                    value_13 = value_12 >= 9007199254740.992
                    value_11 = value_13
                value_14 = value_11
                if not value_11:
                    value_15 = local_t2p_l6568_319934f613_1.get()
                    value_16 = value_15 < 0.0
                    value_14 = value_16
                value_17 = value_14
                if not value_14:
                    value_18 = local_t2p_l6567_6e3162f63c_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                    value_21 = value_20
                    if value_20:
                        value_22 = local_t2p_l6568_319934f613_1.get()
                        value_23 = local_t2p_l6567_6e3162f63c_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                        value_26 = value_22 < value_25
                        value_21 = value_26
                    value_17 = value_21
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("t2p: animation sample requires a live monotonic document timeline")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return None
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_29 = local_t2p_l6568_319934f613_1.get()
                value_30 = value_29 * 1000.0
                local_t2p_l6569_33e52f9f5d_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = local_t2p_l6569_33e52f9f5d_30
                value_33 = local_t2p_l6569_33e52f9f5d_30
                if 1.0 == 0.0:
                    value_34 = float('nan')
                else:
                    try:
                        value_34 = math.fmod(value_33, 1.0)
                    except ValueError:
                        value_34 = float('nan')
                value_35 = value_32 - value_34
                local_t2p_l6570_ef6a40b465_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l6569_33e52f9f5d_30
                value_38 = local_t2p_l6570_ef6a40b465_35
                value_39 = value_37 - value_38
                value_40 = value_39 >= 0.5
                if value_40:
                    try:
                        value_41 = local_t2p_l6570_ef6a40b465_35
                        value_42 = value_41 + 1.0
                        local_t2p_l6570_ef6a40b465_35 = value_42
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = None
                try:
                    value_45 = local_t2p_l6567_6e3162f63c_0.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    value_44 = value_46
                except PortableFault as value_47:
                    value_43 = value_47
                    value_44 = None
                value_48 = local_t2p_l6570_ef6a40b465_35
                if value_43 is not None:
                    raise value_43
                value_44._cell(3).value = value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = None
                try:
                    value_51 = local_t2p_l6567_6e3162f63c_0.get()
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l6570_ef6a40b465_35
                if 1000.0 == 0.0:
                    value_55 = float('nan') if value_54 == 0.0 or math.isnan(value_54) else math.copysign(float('inf'), value_54 * math.copysign(1.0, 1000.0))
                else:
                    value_55 = value_54 / 1000.0
                if value_49 is not None:
                    raise value_49
                value_50._cell(2).value = value_55
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_56 = None
                try:
                    value_58 = local_t2p_l6567_6e3162f63c_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsBrow_1f8830e46f(state, local_t2p_l6571_897328f847_0, local_t2p_l6572_7d74477b0a_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_1f8830e46f"
    with state._heap.frame(state, (local_t2p_l6571_897328f847_0, local_t2p_l6572_7d74477b0a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6571_897328f847_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.invoke()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l6571_897328f847_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                local_t2p_l6573_39ea9881a1_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6571_897328f847_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6572_7d74477b0a_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_animation_state_ts_jsBrow_9c18881be0(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6574_0173588f3e_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l6574_0173588f3e_15
                            value_18 = local_t2p_l6571_897328f847_0.get()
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
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = local_t2p_l6571_897328f847_0.get()
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = local_t2p_l6574_0173588f3e_15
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
                                    local_t2p_l6575_02e08ad377_34 = _roots.bind(_Cell(value_34))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l6575_02e08ad377_34.get()
                                    _stmt_stack[-1].append(value_36)
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = (value_37._fields[13].get() if value_37._addressed & (1 << 13) else value_37._fields[13])
                                    if value_38:
                                        def value_39():
                                            nonlocal local_t2p_l6573_39ea9881a1_9, local_t2p_l6574_0173588f3e_15
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_39()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l6575_02e08ad377_34.get()
                                    _stmt_stack[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = (value_41._fields[12].get() if value_41._addressed & (1 << 12) else value_41._fields[12])
                                    value_43 = value_42 == 1.0
                                    if value_43:
                                        def value_44():
                                            nonlocal local_t2p_l6573_39ea9881a1_9, local_t2p_l6574_0173588f3e_15
                                            with _roots.heap.statement_context:
                                                value_45 = None
                                                try:
                                                    value_47 = local_t2p_l6575_02e08ad377_34.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_46 = value_48
                                                except PortableFault as value_49:
                                                    value_45 = value_49
                                                    value_46 = None
                                                value_50 = local_t2p_l6571_897328f847_0.get()
                                                _stmt_stack[-1].append(value_50)
                                                if value_50 is None:
                                                    raise PortableFault(1, None)
                                                value_51 = value_50.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                                                if 1000000.0 == 0.0:
                                                    value_53 = float('nan') if value_52 == 0.0 or math.isnan(value_52) else math.copysign(float('inf'), value_52 * math.copysign(1.0, 1000000.0))
                                                else:
                                                    value_53 = value_52 / 1000000.0
                                                value_54 = local_t2p_l6575_02e08ad377_34.get()
                                                _stmt_stack[-1].append(value_54)
                                                if value_54 is None:
                                                    raise PortableFault(1, None)
                                                value_55 = value_54.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = (value_55._fields[10].get() if value_55._addressed & (1 << 10) else value_55._fields[10])
                                                if value_56:
                                                    value_58 = local_t2p_l6575_02e08ad377_34.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _stmt_stack[-1].append(value_59)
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
                                                    value_64 = local_t2p_l6575_02e08ad377_34.get()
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
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_67 = None
                                                try:
                                                    value_69 = local_t2p_l6575_02e08ad377_34.get()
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
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_72 = None
                                                try:
                                                    value_74 = local_t2p_l6575_02e08ad377_34.get()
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
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_77 = None
                                                try:
                                                    value_79 = local_t2p_l6575_02e08ad377_34.get()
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
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_82 = local_t2p_l6575_02e08ad377_34.get()
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_83)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_44()
                                    else:
                                        def value_85():
                                            nonlocal local_t2p_l6573_39ea9881a1_9, local_t2p_l6574_0173588f3e_15
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l6575_02e08ad377_34.get()
                                                _stmt_stack[-1].append(value_86)
                                                if value_86 is None:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86.get()
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = (value_87._fields[12].get() if value_87._addressed & (1 << 12) else value_87._fields[12])
                                                value_89 = value_88 == 2.0
                                                if value_89:
                                                    with _roots.heap.statement_context:
                                                        value_90 = None
                                                        try:
                                                            value_92 = local_t2p_l6575_02e08ad377_34.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            _stmt_stack[-1].append(value_93)
                                                            value_91 = value_93
                                                        except PortableFault as value_94:
                                                            value_90 = value_94
                                                            value_91 = None
                                                        value_95 = local_t2p_l6575_02e08ad377_34.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = fn_t2p_rt_browser_animation_state_ts_jsAnim_c16e7a3d4b(state, value_96)
                                                        if value_97:
                                                            value_99 = local_t2p_l6575_02e08ad377_34.get()
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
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
                                                            value_104 = local_t2p_l6575_02e08ad377_34.get()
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
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_107 = None
                                                        try:
                                                            value_109 = local_t2p_l6575_02e08ad377_34.get()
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
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_112 = None
                                                        try:
                                                            value_114 = local_t2p_l6575_02e08ad377_34.get()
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
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_117 = None
                                                        try:
                                                            value_119 = local_t2p_l6575_02e08ad377_34.get()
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
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l6575_02e08ad377_34.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = fn_t2p_rt_browser_animation_state_ts_jsAnim_f66860d576(state, value_123)
                                                else:
                                                    pass
                                        value_85()
                                _stmt_stack.append([])
                                try:
                                    value_125 = local_t2p_l6575_02e08ad377_34.get()
                                    _stmt_stack[-1].append(value_125)
                                    if value_125 is None:
                                        raise PortableFault(1, None)
                                    value_126 = value_125.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = (value_126._fields[5].get() if value_126._addressed & (1 << 5) else value_126._fields[5])
                                    if value_127:
                                        def value_128():
                                            nonlocal local_t2p_l6573_39ea9881a1_9, local_t2p_l6574_0173588f3e_15
                                            _stmt_stack.append([])
                                            try:
                                                value_129 = local_t2p_l6571_897328f847_0.get()
                                                _stmt_stack[-1].append(value_129)
                                                if value_129 is None:
                                                    raise PortableFault(1, None)
                                                value_130 = value_129.get()
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = (value_130._fields[13].get() if value_130._addressed & (1 << 13) else value_130._fields[13])
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = local_t2p_l6575_02e08ad377_34.get()
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = local_t2p_l6573_39ea9881a1_9
                                                if value_131 is None:
                                                    raise PortableFault(1, None)
                                                value_134 = value_131.invoke(value_132, value_133)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_128()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_135 = local_t2p_l6574_0173588f3e_15
                                value_136 = value_135 + 1.0
                                local_t2p_l6574_0173588f3e_15 = value_136
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4(state, local_t2p_l6576_9bede07c76_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_jsBrow_343abe02d4"
    with state._heap.frame(state, (local_t2p_l6576_9bede07c76_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6576_9bede07c76_0.get()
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
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l6576_9bede07c76_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l6577_fe0e790d29_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l6577_fe0e790d29_12)
                    value_15 = value_14
                if value_7 is not None:
                    raise value_7
                value_8._cell(7).value = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l6576_9bede07c76_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = _roots.keep(_WeakMap(state._heap))
                if value_16 is not None:
                    raise value_16
                value_17._cell(8).value = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l6576_9bede07c76_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = _roots.keep(_WeakMap(state._heap))
                if value_22 is not None:
                    raise value_22
                value_23._cell(9).value = value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: document animation clock is not bound")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a(state, local_t2p_l6578_64da6bcb1f_0, local_t2p_l6579_edcdf1aa47_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_568414c84a = True
    with state._heap.frame(state, (local_t2p_l6578_64da6bcb1f_0, local_t2p_l6579_edcdf1aa47_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: getAnimations requires original stylesheet activation")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
                _stmt_stack[-1].append(value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf(state, local_t2p_l6580_abadde4e66_0, local_t2p_l6581_ca580b8a50_1, local_t2p_l6582_7c95d7aaa4_2):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_38f36292bf"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l6580_abadde4e66_0.get()
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l6580_abadde4e66_0, local_t2p_l6581_ca580b8a50_1, local_t2p_l6582_7c95d7aaa4_2, _leaf_result))

def fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714(state) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_149b32f714"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5 = False
def fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5(state, local_t2p_l6583_82491d4dbb_0, local_t2p_l6584_628556d803_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5"
    global _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_state_ts_t2p_st_8a083033b5 = True
    with state._heap.frame(state, (local_t2p_l6583_82491d4dbb_0, local_t2p_l6584_628556d803_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: CSS rendering-frame events require their original owner")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
                _stmt_stack[-1].append(value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308(state):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71386_13577f722a_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71386_13577f722a_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_animation_state_ts_t2p_u7_f74e013a0b(state):
    "Generated function: fn_t2p_rt_browser_animation_state_ts_t2p_u7_f74e013a0b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_animation_state_ts_absent_f5c26e5308(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
