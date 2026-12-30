# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l0_f2d30b3280_0.get()
                        _stmt_stack[-1].append(value_3)
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l2_2f5406a576_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l2_2f5406a576_4)
                            value_7 = value_6
                        value_8 = local_t2p_l1_135d58562b_1.get()
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _roots.keep(Type_t2p_rt_browser_event_dispatch_ts_JsBrows_5f9a380c56(value_10, value_3, value_7, value_8))
                        local_t2p_l3_4724bf89c3_11 = _roots.bind(_Cell(value_11))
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
                    value_13 = _roots.keep(local_t2p_l3_4724bf89c3_11)
                    value_14 = value_13
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db, unit_302496467c1c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                        value_10 = local_t2p_l5_b0cb50bf84_1.get()
                        value_11 = local_t2p_l6_67104717c4_2.get()
                        value_12 = local_t2p_l7_cf2c831fd4_3.get()
                        value_13 = local_t2p_l8_73d7c64049_4.get()
                        value_14 = local_t2p_l9_48b1474cb7_5.get()
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l10_bfb1783f2d_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l10_bfb1783f2d_17)
                            value_20 = value_19
                        value_21 = _roots.keep(Type_t2p_rt_browser_event_dispatch_ts_JsBrows_93a1b417d4(False, value_8, value_9, value_7, value_10, value_11, value_12, value_13, value_14, value_15, value_16, 0.0, False, False, False, False, False, "", False, False, value_20))
                        local_t2p_l11_3de17e38ad_21 = _roots.bind(_Cell(value_21))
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
                    value_23 = _roots.keep(local_t2p_l11_3de17e38ad_21)
                    value_24 = value_23
                _roots.operands[0].append(value_24)
                return value_24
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834"
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l12_ce5cecb714_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l13_7c5e0b83ce_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14_1e0578a88a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l15_c11a0aeb31_3.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l16_0ee134e0ea_4.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l17_abcbcd630c_5.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2 = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2 = True
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l24_80c640f929_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l24_80c640f929_6
                            value_9 = local_t2p_l18_8601e4b9fd_0.get()
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_8 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = local_t2p_l18_8601e4b9fd_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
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
                                    value_25 = value_21.cells[value_24].get()
                                    local_t2p_l25_e68f9c066f_25 = value_25
                                    _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_25)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l25_e68f9c066f_25
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                                    value_30 = not (value_29)
                                    value_31 = value_30
                                    if value_30:
                                        value_32 = local_t2p_l25_e68f9c066f_25
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                        value_35 = local_t2p_l19_4c1a73dcb3_1.get()
                                        value_36 = value_34 == value_35
                                        value_31 = value_36
                                    value_37 = value_31
                                    if value_31:
                                        value_38 = local_t2p_l25_e68f9c066f_25
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                                        value_41 = local_t2p_l21_5df930dc86_3.get()
                                        value_42 = value_40 == value_41
                                        value_37 = value_42
                                    value_43 = value_37
                                    if value_37:
                                        value_44 = local_t2p_l25_e68f9c066f_25
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l20_414de710bd_2.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_47, value_49)
                                        value_43 = value_50
                                    if value_43:
                                        def value_51():
                                            nonlocal local_t2p_l24_80c640f929_6
                                            with _roots.heap.statement_context:
                                                raise _Return(False)
                                        value_51()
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
                                value_52 = local_t2p_l24_80c640f929_6
                                value_53 = value_52 + 1.0
                                local_t2p_l24_80c640f929_6 = value_53
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_54 = local_t2p_l18_8601e4b9fd_0.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l19_4c1a73dcb3_1.get()
                        value_59 = local_t2p_l20_414de710bd_2.get()
                        value_60 = local_t2p_l21_5df930dc86_3.get()
                        value_61 = local_t2p_l22_ac72df1520_4.get()
                        value_62 = local_t2p_l23_70c7383ef8_5.get()
                        value_63 = Type_t2p_rt_browser_event_dispatch_ts_JsBrows_b9f62feffe(value_58, value_59, value_60, value_61, value_62, False)
                        local_t2p_l26_3953cfda15_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l26_3953cfda15_63)
                    value_66 = value_65
                value_67 = value_57.capacity
                try:
                    value_57.cells.append(_Cell(value_66))
                    value_68 = len(value_57.cells)
                    value_57.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                    if value_57.capacity != value_67:
                        value_57.owner = object()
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
            try:
                return True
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

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3 = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3 = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l31_c45a39a612_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l31_c45a39a612_4
                            value_7 = local_t2p_l27_bbe1d21ecf_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_6 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = local_t2p_l27_bbe1d21ecf_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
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
                                    value_23 = value_19.cells[value_22].get()
                                    local_t2p_l32_adacdc6612_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l32_adacdc6612_23.get()
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                                    value_28 = local_t2p_l28_fa5f01525c_1.get()
                                    value_29 = value_27 == value_28
                                    value_30 = value_29
                                    if value_29:
                                        value_31 = local_t2p_l32_adacdc6612_23.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                        value_34 = local_t2p_l30_f4b3324412_3.get()
                                        value_35 = value_33 == value_34
                                        value_30 = value_35
                                    value_36 = value_30
                                    if value_30:
                                        value_37 = local_t2p_l32_adacdc6612_23.get()
                                        _stmt_stack[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = local_t2p_l29_4c5d1997b2_2.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_40, value_42)
                                        value_36 = value_43
                                    if value_36:
                                        def value_44():
                                            nonlocal local_t2p_l31_c45a39a612_4
                                            try:
                                                value_45 = None
                                                try:
                                                    value_47 = local_t2p_l32_adacdc6612_23.get()
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    value_46 = value_48
                                                except PortableFault as value_49:
                                                    value_45 = value_49
                                                    value_46 = None
                                                if value_45 is not None:
                                                    raise value_45
                                                value_46._cell(5).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_44()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l31_c45a39a612_4
                                value_51 = value_50 + 1.0
                                local_t2p_l31_c45a39a612_4 = value_51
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, local_t2p_l33_2273933e52_0) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762"
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l33_2273933e52_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[13].get() if value_7._addressed & (1 << 13) else value_7._fields[13])
                    value_9 = not (value_8)
                    value_5 = value_9
                if value_5:
                    try:
                        value_10 = None
                        try:
                            value_12 = local_t2p_l33_2273933e52_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_11 = value_13
                        except PortableFault as value_14:
                            value_10 = value_14
                            value_11 = None
                        if value_10 is not None:
                            raise value_10
                        value_11._cell(14).value = True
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9"
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l34_ff37ecc8ca_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                if value_3 is not None:
                    raise value_3
                value_4._cell(16).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l35_b2aa569bbd_1.get()
                if value_8:
                    try:
                        value_9 = None
                        try:
                            value_11 = local_t2p_l34_ff37ecc8ca_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_10 = value_12
                        except PortableFault as value_13:
                            value_9 = value_13
                            value_10 = None
                        if value_9 is not None:
                            raise value_9
                        value_10._cell(15).value = True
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055 = False
def fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055 = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, local_t2p_l40_8779ef86a9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l41_2e65edf862_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l41_2e65edf862_6)
                    value_9 = value_8
                local_t2p_l42_cf6373f4d7_9 = _roots.bind(_Cell(value_9))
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
                    local_t2p_l43_afdf41e8b9_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l43_afdf41e8b9_10
                            value_13 = local_t2p_l36_817f2a98e4_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_12 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l36_817f2a98e4_0.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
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
                                    value_29 = value_25.cells[value_28].get()
                                    local_t2p_l44_98e87f3811_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l44_98e87f3811_29.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                    value_34 = local_t2p_l37_91a9f6584d_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                                    value_37 = value_33 == value_36
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l39_f5e4bdac94_3.get()
                                        value_40 = value_39 == 0.0
                                        value_41 = value_40
                                        if not value_40:
                                            value_42 = local_t2p_l39_f5e4bdac94_3.get()
                                            value_43 = value_42 == 1.0
                                            value_44 = value_43
                                            if value_43:
                                                value_45 = local_t2p_l44_98e87f3811_29.get()
                                                _stmt_stack[-1].append(value_45)
                                                if value_45 is None:
                                                    raise PortableFault(1, None)
                                                value_46 = value_45.get()
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                                                value_44 = value_47
                                            value_41 = value_44
                                        value_48 = value_41
                                        if not value_41:
                                            value_49 = local_t2p_l39_f5e4bdac94_3.get()
                                            value_50 = value_49 == 2.0
                                            value_51 = value_50
                                            if value_50:
                                                value_52 = local_t2p_l44_98e87f3811_29.get()
                                                _stmt_stack[-1].append(value_52)
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                                                value_55 = not (value_54)
                                                value_51 = value_55
                                            value_48 = value_51
                                        value_38 = value_48
                                    if value_38:
                                        def value_56():
                                            nonlocal local_t2p_l43_afdf41e8b9_10
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l42_cf6373f4d7_9.get()
                                                _stmt_stack[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = local_t2p_l44_98e87f3811_29.get()
                                                _stmt_stack[-1].append(value_59)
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
                            try:
                                value_62 = local_t2p_l43_afdf41e8b9_10
                                value_63 = value_62 + 1.0
                                local_t2p_l43_afdf41e8b9_10 = value_63
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_64 = None
                try:
                    value_66 = local_t2p_l37_91a9f6584d_1.get()
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    value_65 = value_67
                except PortableFault as value_68:
                    value_64 = value_68
                    value_65 = None
                value_69 = local_t2p_l36_817f2a98e4_0.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                if value_64 is not None:
                    raise value_64
                value_65._cell(10).value = value_71
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_72 = None
                try:
                    value_74 = local_t2p_l37_91a9f6584d_1.get()
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74.get()
                    value_73 = value_75
                except PortableFault as value_76:
                    value_72 = value_76
                    value_73 = None
                value_77 = local_t2p_l38_1ba6fabe56_2.get()
                if value_72 is not None:
                    raise value_72
                value_73._cell(11).value = value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_78 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l45_43479e4ff3_79 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_81 = local_t2p_l45_43479e4ff3_79
                                        value_82 = local_t2p_l42_cf6373f4d7_9.get()
                                        if value_82 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.get()
                                        value_84 = len(value_83.cells)
                                        value_85 = int(value_84) & ((1 << 64) - 1)
                                        value_86 = float(value_85)
                                        value_87 = value_81 < value_86
                                        value_88 = value_87
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_88:
                                        break
                                    try:
                                        def value_89():
                                            nonlocal local_t2p_l45_43479e4ff3_79
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_90 = local_t2p_l42_cf6373f4d7_9.get()
                                                    if value_90 is None:
                                                        raise PortableFault(1, None)
                                                    value_91 = value_90.get()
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
                                                    value_95 = value_91.cells[value_94].get()
                                                    local_t2p_l46_1d7e83e9bb_95 = value_95
                                                    _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_95)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_97 = local_t2p_l37_91a9f6584d_1.get()
                                                    _stmt_stack[-1].append(value_97)
                                                    if value_97 is None:
                                                        raise PortableFault(1, None)
                                                    value_98 = value_97.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = (value_98._fields[15].get() if value_98._addressed & (1 << 15) else value_98._fields[15])
                                                    if value_99:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_100 = local_t2p_l46_1d7e83e9bb_95
                                                    if value_100 is None:
                                                        raise PortableFault(1, None)
                                                    value_101 = value_100.get()
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = (value_101._fields[5].get() if value_101._addressed & (1 << 5) else value_101._fields[5])
                                                    if value_102:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_103 = local_t2p_l46_1d7e83e9bb_95
                                                    if value_103 is None:
                                                        raise PortableFault(1, None)
                                                    value_104 = value_103.get()
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = (value_104._fields[3].get() if value_104._addressed & (1 << 3) else value_104._fields[3])
                                                    if value_105:
                                                        try:
                                                            value_106 = None
                                                            try:
                                                                value_108 = local_t2p_l46_1d7e83e9bb_95
                                                                if value_108 is None:
                                                                    raise PortableFault(1, None)
                                                                value_109 = value_108.get()
                                                                value_107 = value_109
                                                            except PortableFault as value_110:
                                                                value_106 = value_110
                                                                value_107 = None
                                                            if value_106 is not None:
                                                                raise value_106
                                                            value_107._cell(5).value = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                                try:
                                                    value_111 = None
                                                    try:
                                                        value_113 = local_t2p_l37_91a9f6584d_1.get()
                                                        if value_113 is None:
                                                            raise PortableFault(1, None)
                                                        value_114 = value_113.get()
                                                        value_112 = value_114
                                                    except PortableFault as value_115:
                                                        value_111 = value_115
                                                        value_112 = None
                                                    value_116 = local_t2p_l46_1d7e83e9bb_95
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116.get()
                                                    value_118 = (value_117._fields[4].get() if value_117._addressed & (1 << 4) else value_117._fields[4])
                                                    if value_111 is not None:
                                                        raise value_111
                                                    value_112._cell(13).value = value_118
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_119 = local_t2p_l36_817f2a98e4_0.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    if value_119 is None:
                                                        raise PortableFault(1, None)
                                                    value_120 = value_119.get()
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = (value_120._fields[0].get() if value_120._addressed & (1 << 0) else value_120._fields[0])
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l37_91a9f6584d_1.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    if value_122 is None:
                                                        raise PortableFault(1, None)
                                                    value_123 = value_122.get()
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = (value_123._fields[3].get() if value_123._addressed & (1 << 3) else value_123._fields[3])
                                                    _stmt_stack[-1].append(value_124)
                                                    if value_121 is None:
                                                        raise PortableFault(1, None)
                                                    value_125 = value_121.invoke(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    local_t2p_l47_e24738c294_125 = value_125
                                                    _roots.scopes[-1].append(local_t2p_l47_e24738c294_125)
                                                with _roots.heap.statement_context:
                                                    value_127 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_129 = local_t2p_l46_1d7e83e9bb_95
                                                                if value_129 is None:
                                                                    raise PortableFault(1, None)
                                                                value_130 = value_129.get()
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_132)
                                                                if value_133:
                                                                    with _roots.heap.statement_context:
                                                                        value_134 = local_t2p_l46_1d7e83e9bb_95
                                                                        if value_134 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_135 = value_134.get()
                                                                        _stmt_stack[-1].append(value_135)
                                                                        value_136 = (value_135._fields[1].get() if value_135._addressed & (1 << 1) else value_135._fields[1])
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = _Cell(value_136)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = local_t2p_l36_817f2a98e4_0.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        if value_138 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_139 = value_138.get()
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = (value_139._fields[1].get() if value_139._addressed & (1 << 1) else value_139._fields[1])
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_142 = local_t2p_l37_91a9f6584d_1.get()
                                                                                if value_142 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_143 = value_142.get()
                                                                                value_144 = (value_143._fields[3].get() if value_143._addressed & (1 << 3) else value_143._fields[3])
                                                                                value_145 = _Cell(value_144)
                                                                                value_146 = _Vector([value_145], 1)
                                                                                local_t2p_l48_6e13c3f6c3_146 = _roots.bind(_Cell(value_146))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_148 = _roots.keep(local_t2p_l48_6e13c3f6c3_146)
                                                                            value_149 = value_148
                                                                        value_150 = _Cell(value_149)
                                                                        _stmt_stack[-1].append(value_150)
                                                                        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_137, value_141, value_150)
                                                                        _stmt_stack[-1].append(value_151)
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_152 = local_t2p_l46_1d7e83e9bb_95
                                                                            if value_152 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_153 = value_152.get()
                                                                            _stmt_stack[-1].append(value_153)
                                                                            value_154 = (value_153._fields[1].get() if value_153._addressed & (1 << 1) else value_153._fields[1])
                                                                            _stmt_stack[-1].append(value_154)
                                                                            value_155 = _Cell(value_154)
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = _Cell("handleEvent")
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            local_t2p_l49_dfa465f779_157 = value_157
                                                                            _roots.scopes[-1].append(local_t2p_l49_dfa465f779_157)
                                                                        with _roots.heap.statement_context:
                                                                            value_159 = local_t2p_l49_dfa465f779_157
                                                                            value_160 = _Cell(value_159)
                                                                            _stmt_stack[-1].append(value_160)
                                                                            value_161 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_160)
                                                                            value_162 = not (value_161)
                                                                            if value_162:
                                                                                with _roots.heap.statement_context:
                                                                                    value_163 = _Cell("t2p: noncallable EventListener.handleEvent needs its original callback diagnostic")
                                                                                    _stmt_stack[-1].append(value_163)
                                                                                    value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_163)
                                                                                    _stmt_stack[-1].append(value_164)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_165 = local_t2p_l49_dfa465f779_157
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = local_t2p_l46_1d7e83e9bb_95
                                                                            if value_167 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_168 = value_167.get()
                                                                            _stmt_stack[-1].append(value_168)
                                                                            value_169 = (value_168._fields[1].get() if value_168._addressed & (1 << 1) else value_168._fields[1])
                                                                            _stmt_stack[-1].append(value_169)
                                                                            value_170 = _Cell(value_169)
                                                                            _stmt_stack[-1].append(value_170)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_171 = local_t2p_l37_91a9f6584d_1.get()
                                                                                    if value_171 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_172 = value_171.get()
                                                                                    value_173 = (value_172._fields[3].get() if value_172._addressed & (1 << 3) else value_172._fields[3])
                                                                                    value_174 = _Cell(value_173)
                                                                                    value_175 = _Vector([value_174], 1)
                                                                                    local_t2p_l50_a93244f920_175 = _roots.bind(_Cell(value_175))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_177 = _roots.keep(local_t2p_l50_a93244f920_175)
                                                                                value_178 = value_177
                                                                            value_179 = _Cell(value_178)
                                                                            _stmt_stack[-1].append(value_179)
                                                                            value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_166, value_170, value_179)
                                                                            _stmt_stack[-1].append(value_180)
                                                        except _Thrown as value_128:
                                                            if value_128.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l51_495981ac44_180 = _roots.bind(_Cell(value_128.value))
                                                                    with _roots.heap.statement_context:
                                                                        value_182 = local_t2p_l36_817f2a98e4_0.get()
                                                                        _stmt_stack[-1].append(value_182)
                                                                        if value_182 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_183 = value_182.get()
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = (value_183._fields[3].get() if value_183._addressed & (1 << 3) else value_183._fields[3])
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = local_t2p_l51_495981ac44_180.get()
                                                                        _stmt_stack[-1].append(value_185)
                                                                        if value_184 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_186 = value_184.invoke(value_185)
                                                            else:
                                                                raise
                                                    except BaseException as value_128:
                                                        value_127 = value_128
                                                    if not isinstance(value_127, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_127):
                                                                with _roots.heap.statement_context:
                                                                    value_187 = local_t2p_l36_817f2a98e4_0.get()
                                                                    _stmt_stack[-1].append(value_187)
                                                                    if value_187 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_188 = value_187.get()
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = (value_188._fields[0].get() if value_188._addressed & (1 << 0) else value_188._fields[0])
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = local_t2p_l47_e24738c294_125
                                                                    if value_189 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_191 = value_189.invoke(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                try:
                                                                    value_192 = None
                                                                    try:
                                                                        value_194 = local_t2p_l37_91a9f6584d_1.get()
                                                                        if value_194 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_195 = value_194.get()
                                                                        value_193 = value_195
                                                                    except PortableFault as value_196:
                                                                        value_192 = value_196
                                                                        value_193 = None
                                                                    if value_192 is not None:
                                                                        raise value_192
                                                                    value_193._cell(13).value = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_197 = local_t2p_l40_8779ef86a9_4.get()
                                                                    _stmt_stack[-1].append(value_197)
                                                                    if value_197 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_198 = value_197.invoke()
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
                                        def value_199():
                                            nonlocal local_t2p_l45_43479e4ff3_79
                                            try:
                                                value_200 = local_t2p_l45_43479e4ff3_79
                                                value_201 = value_200 + 1.0
                                                local_t2p_l45_43479e4ff3_79 = value_201
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_199()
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_202 = _Vector([], 0)
                                            local_t2p_l52_4223434bf1_202 = _roots.bind(_Cell(value_202))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_204 = _roots.keep(local_t2p_l52_4223434bf1_202)
                                        value_205 = value_204
                                    local_t2p_l53_5fc9cb59f5_205 = _roots.bind(_Cell(value_205))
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
                                        local_t2p_l54_0591951947_206 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_208 = local_t2p_l54_0591951947_206
                                                value_209 = local_t2p_l36_817f2a98e4_0.get()
                                                if value_209 is None:
                                                    raise PortableFault(1, None)
                                                value_210 = value_209.get()
                                                value_211 = (value_210._fields[2].get() if value_210._addressed & (1 << 2) else value_210._fields[2])
                                                if value_211 is None:
                                                    raise PortableFault(1, None)
                                                value_212 = value_211.get()
                                                value_213 = len(value_212.cells)
                                                value_214 = int(value_213) & ((1 << 64) - 1)
                                                value_215 = float(value_214)
                                                value_216 = value_208 < value_215
                                                value_217 = value_216
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_217:
                                                break
                                            try:
                                                def value_218():
                                                    nonlocal local_t2p_l54_0591951947_206
                                                    with _roots.heap.statement_context:
                                                        value_219 = local_t2p_l36_817f2a98e4_0.get()
                                                        _stmt_stack[-1].append(value_219)
                                                        if value_219 is None:
                                                            raise PortableFault(1, None)
                                                        value_220 = value_219.get()
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = (value_220._fields[2].get() if value_220._addressed & (1 << 2) else value_220._fields[2])
                                                        _stmt_stack[-1].append(value_221)
                                                        if value_221 is None:
                                                            raise PortableFault(1, None)
                                                        value_222 = value_221.get()
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = local_t2p_l54_0591951947_206
                                                        value_224 = value_223
                                                        if math.isnan(value_224):
                                                            value_224 = 0
                                                        elif math.isinf(value_224):
                                                            value_224 = ((1 << 64) - 1) if value_224 > 0 else 0
                                                        else:
                                                            value_224 = int(value_224)
                                                        value_225 = int(value_224) & ((1 << 64) - 1)
                                                        if value_225 < 0 or value_225 >= len(value_222.cells):
                                                            raise PortableFault(1, None)
                                                        value_226 = value_222.cells[value_225].get()
                                                        _stmt_stack[-1].append(value_226)
                                                        if value_226 is None:
                                                            raise PortableFault(1, None)
                                                        value_227 = value_226.get()
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = (value_227._fields[5].get() if value_227._addressed & (1 << 5) else value_227._fields[5])
                                                        value_229 = not (value_228)
                                                        if value_229:
                                                            with _roots.heap.statement_context:
                                                                value_230 = local_t2p_l53_5fc9cb59f5_205.get()
                                                                _stmt_stack[-1].append(value_230)
                                                                if value_230 is None:
                                                                    raise PortableFault(1, None)
                                                                value_231 = value_230.get()
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = local_t2p_l36_817f2a98e4_0.get()
                                                                _stmt_stack[-1].append(value_232)
                                                                if value_232 is None:
                                                                    raise PortableFault(1, None)
                                                                value_233 = value_232.get()
                                                                _stmt_stack[-1].append(value_233)
                                                                value_234 = (value_233._fields[2].get() if value_233._addressed & (1 << 2) else value_233._fields[2])
                                                                _stmt_stack[-1].append(value_234)
                                                                if value_234 is None:
                                                                    raise PortableFault(1, None)
                                                                value_235 = value_234.get()
                                                                _stmt_stack[-1].append(value_235)
                                                                value_236 = local_t2p_l54_0591951947_206
                                                                value_237 = value_236
                                                                if math.isnan(value_237):
                                                                    value_237 = 0
                                                                elif math.isinf(value_237):
                                                                    value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                                                                else:
                                                                    value_237 = int(value_237)
                                                                value_238 = int(value_237) & ((1 << 64) - 1)
                                                                if value_238 < 0 or value_238 >= len(value_235.cells):
                                                                    raise PortableFault(1, None)
                                                                value_239 = value_235.cells[value_238].get()
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = value_231.capacity
                                                                try:
                                                                    value_231.cells.append(_Cell(value_239))
                                                                    value_241 = len(value_231.cells)
                                                                    value_231.capacity = value_240 if value_241 <= value_240 else max(value_241, max(1, value_240 * 2))
                                                                    if value_231.capacity != value_240:
                                                                        value_231.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_218()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_242():
                                                    nonlocal local_t2p_l54_0591951947_206
                                                    try:
                                                        value_243 = local_t2p_l54_0591951947_206
                                                        value_244 = value_243 + 1.0
                                                        local_t2p_l54_0591951947_206 = value_244
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_242()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_245 = None
                                    try:
                                        value_247 = local_t2p_l36_817f2a98e4_0.get()
                                        if value_247 is None:
                                            raise PortableFault(1, None)
                                        value_248 = value_247.get()
                                        value_246 = value_248
                                    except PortableFault as value_249:
                                        value_245 = value_249
                                        value_246 = None
                                    value_250 = local_t2p_l53_5fc9cb59f5_205.get()
                                    if value_245 is not None:
                                        raise value_245
                                    value_246._cell(2).value = value_250
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                    except BaseException as value_79:
                        value_78 = value_79
                if value_78 is not None:
                    raise value_78
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8"
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l55_88de113ff7_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l56_3eec12e389_1.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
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
                value_12 = value_9.cells[value_11].get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                if value_3 is not None:
                    raise value_3
                value_4._cell(9).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l55_88de113ff7_0.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(12).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l55_88de113ff7_0.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l57_b6d032597d_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l57_b6d032597d_25)
                    value_28 = value_27
                if value_20 is not None:
                    raise value_20
                value_21._cell(20).value = value_28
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
                try:
                    local_t2p_l58_6c79e4146d_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l58_6c79e4146d_28
                            value_31 = local_t2p_l56_3eec12e389_1.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_30 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l55_88de113ff7_0.get()
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = (value_39._fields[20].get() if value_39._addressed & (1 << 20) else value_39._fields[20])
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l56_3eec12e389_1.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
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
                                value_47 = value_43.cells[value_46].get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                _stmt_stack[-1].append(value_49)
                                value_50 = value_41.capacity
                                try:
                                    value_41.cells.append(_Cell(value_49))
                                    value_51 = len(value_41.cells)
                                    value_41.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                    if value_41.capacity != value_50:
                                        value_41.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l58_6c79e4146d_28
                                value_53 = value_52 + 1.0
                                local_t2p_l58_6c79e4146d_28 = value_53
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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

_linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12 = False
def fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, local_t2p_l59_1390630493_0) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12 = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l59_1390630493_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                if value_2 is not None:
                    raise value_2
                value_3._cell(12).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l59_1390630493_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_12)
                if value_7 is not None:
                    raise value_7
                value_8._cell(10).value = value_12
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
                value_13 = None
                try:
                    value_15 = local_t2p_l59_1390630493_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(11).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l59_1390630493_0.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                if value_18 is not None:
                    raise value_18
                value_19._cell(15).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l59_1390630493_0.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                if value_23 is not None:
                    raise value_23
                value_24._cell(16).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l59_1390630493_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                if value_28 is not None:
                    raise value_28
                value_29._cell(13).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l59_1390630493_0.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_34 = value_36
                except PortableFault as value_37:
                    value_33 = value_37
                    value_34 = None
                with _roots.heap.scope_context:
                    try:
                        value_38 = _Vector([], 0)
                        local_t2p_l60_9f8a8b22eb_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l60_9f8a8b22eb_38)
                    value_41 = value_40
                if value_33 is not None:
                    raise value_33
                value_34._cell(20).value = value_41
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821"
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l62_b3013a9588_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l61_2f58a2b6a6_0.get()
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l63_db453540ac_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l63_db453540ac_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, value_4, value_11)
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
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l62_b3013a9588_1.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[16].get() if value_16._addressed & (1 << 16) else value_16._fields[16])
                            value_18 = not (value_17)
                            if value_18:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l61_2f58a2b6a6_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = local_t2p_l62_b3013a9588_1.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_24)
                                    def value_25():
                                        def invoke():
                                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                        def clone():
                                            return value_25()
                                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                    value_26 = _roots.keep(value_25())
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_20, value_22, value_23, value_24, value_27)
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
                    except _Thrown as value_14:
                        raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l62_b3013a9588_1.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, value_30)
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
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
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
                value_32 = local_t2p_l62_b3013a9588_1.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[14].get() if value_33._addressed & (1 << 14) else value_33._fields[14])
                value_35 = not (value_34)
                raise _Return(value_35)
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670"
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l64_adcd6ff785_0.get()
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l67_c324e1f797_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l67_c324e1f797_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, value_5, value_12)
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
                value_14 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l65_f9c133897b_1.get()
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = (value_17._fields[16].get() if value_17._addressed & (1 << 16) else value_17._fields[16])
                            value_19 = not (value_18)
                            if value_19:
                                _stmt_stack.append([])
                                try:
                                    value_20 = local_t2p_l64_adcd6ff785_0.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = local_t2p_l65_f9c133897b_1.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l66_5e235f308e_2.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_21, value_23, value_24, value_25, value_27)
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
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l65_f9c133897b_1.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, value_30)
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
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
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
                value_32 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[14].get() if value_33._addressed & (1 << 14) else value_33._fields[14])
                value_35 = not (value_34)
                raise _Return(value_35)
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

_linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b = False
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 == 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: DOM dispatch requires its original target")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                        raise _Return(False)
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
                value_11 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, value_12, value_14)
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
                value_16 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            try:
                                value_18 = local_t2p_l68_7c1e8a52bd_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = len(value_19.cells)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                value_22 = float(value_21)
                                value_23 = value_22 - 1.0
                                local_t2p_l70_df915044d4_23 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_25 = local_t2p_l70_df915044d4_23
                                        value_26 = value_25 >= 1.0
                                        value_27 = value_26
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_27:
                                        break
                                    try:
                                        def value_28():
                                            nonlocal local_t2p_l70_df915044d4_23
                                            with _roots.heap.statement_context:
                                                value_29 = local_t2p_l69_b7c6e616fa_1.get()
                                                _stmt_stack[-1].append(value_29)
                                                if value_29 is None:
                                                    raise PortableFault(1, None)
                                                value_30 = value_29.get()
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = (value_30._fields[16].get() if value_30._addressed & (1 << 16) else value_30._fields[16])
                                                value_32 = not (value_31)
                                                if value_32:
                                                    with _roots.heap.statement_context:
                                                        value_33 = local_t2p_l68_7c1e8a52bd_0.get()
                                                        _stmt_stack[-1].append(value_33)
                                                        if value_33 is None:
                                                            raise PortableFault(1, None)
                                                        value_34 = value_33.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = local_t2p_l70_df915044d4_23
                                                        value_36 = value_35
                                                        if math.isnan(value_36):
                                                            value_36 = 0
                                                        elif math.isinf(value_36):
                                                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                                        else:
                                                            value_36 = int(value_36)
                                                        value_37 = int(value_36) & ((1 << 64) - 1)
                                                        if value_37 < 0 or value_37 >= len(value_34.cells):
                                                            raise PortableFault(1, None)
                                                        value_38 = value_34.cells[value_37].get()
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = _Cell(value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = local_t2p_l69_b7c6e616fa_1.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_43)
                                                        def value_44():
                                                            def invoke():
                                                                return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                                            def clone():
                                                                return value_44()
                                                            return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                                        value_45 = _roots.keep(value_44())
                                                        value_46 = _Cell(value_45)
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_39, value_41, value_42, value_43, value_46)
                                                else:
                                                    pass
                                        value_28()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_48():
                                            nonlocal local_t2p_l70_df915044d4_23
                                            try:
                                                value_49 = local_t2p_l70_df915044d4_23
                                                value_50 = value_49 - 1.0
                                                local_t2p_l70_df915044d4_23 = value_50
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_48()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l69_b7c6e616fa_1.get()
                            _stmt_stack[-1].append(value_51)
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = (value_52._fields[16].get() if value_52._addressed & (1 << 16) else value_52._fields[16])
                            value_54 = not (value_53)
                            if value_54:
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l68_7c1e8a52bd_0.get()
                                    _stmt_stack[-1].append(value_55)
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    _stmt_stack[-1].append(value_56)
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
                                    value_59 = value_56.cells[value_58].get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l69_b7c6e616fa_1.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_64)
                                    def value_65():
                                        def invoke():
                                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                        def clone():
                                            return value_65()
                                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                    value_66 = _roots.keep(value_65())
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_60, value_62, value_63, value_64, value_67)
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
                            value_69 = local_t2p_l69_b7c6e616fa_1.get()
                            _stmt_stack[-1].append(value_69)
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = (value_70._fields[16].get() if value_70._addressed & (1 << 16) else value_70._fields[16])
                            value_72 = not (value_71)
                            if value_72:
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l68_7c1e8a52bd_0.get()
                                    _stmt_stack[-1].append(value_73)
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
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
                                    value_77 = value_74.cells[value_76].get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l69_b7c6e616fa_1.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_82)
                                    def value_83():
                                        def invoke():
                                            return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                        def clone():
                                            return value_83()
                                        return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                    value_84 = _roots.keep(value_83())
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_78, value_80, value_81, value_82, value_85)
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
                        with _roots.heap.statement_context:
                            value_87 = local_t2p_l69_b7c6e616fa_1.get()
                            _stmt_stack[-1].append(value_87)
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                            if value_89:
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l71_410ee583b3_89 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_91 = local_t2p_l71_410ee583b3_89
                                                value_92 = local_t2p_l68_7c1e8a52bd_0.get()
                                                if value_92 is None:
                                                    raise PortableFault(1, None)
                                                value_93 = value_92.get()
                                                value_94 = len(value_93.cells)
                                                value_95 = int(value_94) & ((1 << 64) - 1)
                                                value_96 = float(value_95)
                                                value_97 = value_91 < value_96
                                                value_98 = value_97
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_98:
                                                break
                                            try:
                                                def value_99():
                                                    nonlocal local_t2p_l71_410ee583b3_89
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l69_b7c6e616fa_1.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        if value_100 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_100.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = (value_101._fields[16].get() if value_101._addressed & (1 << 16) else value_101._fields[16])
                                                        value_103 = not (value_102)
                                                        if value_103:
                                                            with _roots.heap.statement_context:
                                                                value_104 = local_t2p_l68_7c1e8a52bd_0.get()
                                                                _stmt_stack[-1].append(value_104)
                                                                if value_104 is None:
                                                                    raise PortableFault(1, None)
                                                                value_105 = value_104.get()
                                                                _stmt_stack[-1].append(value_105)
                                                                value_106 = local_t2p_l71_410ee583b3_89
                                                                value_107 = value_106
                                                                if math.isnan(value_107):
                                                                    value_107 = 0
                                                                elif math.isinf(value_107):
                                                                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                                                else:
                                                                    value_107 = int(value_107)
                                                                value_108 = int(value_107) & ((1 << 64) - 1)
                                                                if value_108 < 0 or value_108 >= len(value_105.cells):
                                                                    raise PortableFault(1, None)
                                                                value_109 = value_105.cells[value_108].get()
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = _Cell(value_109)
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = local_t2p_l69_b7c6e616fa_1.get()
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = _Cell(value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = _Cell(3.0)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = _Cell(2.0)
                                                                _stmt_stack[-1].append(value_114)
                                                                def value_115():
                                                                    def invoke():
                                                                        return fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f(state)
                                                                    def clone():
                                                                        return value_115()
                                                                    return _Function(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_noCheck_bcd484647f), (state, ))
                                                                value_116 = _roots.keep(value_115())
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, value_110, value_112, value_113, value_114, value_117)
                                                        else:
                                                            pass
                                                value_99()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_119():
                                                    nonlocal local_t2p_l71_410ee583b3_89
                                                    try:
                                                        value_120 = local_t2p_l71_410ee583b3_89
                                                        value_121 = value_120 + 1.0
                                                        local_t2p_l71_410ee583b3_89 = value_121
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_119()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                            else:
                                pass
                    except _Thrown as value_17:
                        raise
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            _stmt_stack.append([])
                            try:
                                value_122 = local_t2p_l69_b7c6e616fa_1.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, value_123)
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
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
            _stmt_stack.append([])
            try:
                value_125 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = (value_126._fields[14].get() if value_126._addressed & (1 << 14) else value_126._fields[14])
                value_128 = not (value_127)
                raise _Return(value_128)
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2(state, local_t2p_l72_8a8b358134_0) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2"
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l73_0c46b7f83c_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l73_0c46b7f83c_1
                            value_4 = local_t2p_l72_8a8b358134_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            try:
                                value_13 = None
                                try:
                                    value_15 = local_t2p_l72_8a8b358134_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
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
                                    value_22 = value_18.cells[value_21].get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_14 = value_23
                                except PortableFault as value_24:
                                    value_13 = value_24
                                    value_14 = None
                                if value_13 is not None:
                                    raise value_13
                                value_14._cell(5).value = True
                            finally:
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
                                value_25 = local_t2p_l73_0c46b7f83c_1
                                value_26 = value_25 + 1.0
                                local_t2p_l73_0c46b7f83c_1 = value_26
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_27 = None
                try:
                    value_29 = local_t2p_l72_8a8b358134_0.get()
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                with _roots.heap.scope_context:
                    try:
                        value_32 = _Vector([], 0)
                        local_t2p_l74_dfd2936577_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l74_dfd2936577_32)
                    value_35 = value_34
                if value_27 is not None:
                    raise value_27
                value_28._cell(2).value = value_35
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

_linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea = False
def fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea(state, local_t2p_l75_8904cfc5f1_0):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea = True
    with state._heap.frame(state, (local_t2p_l75_8904cfc5f1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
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
