# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_event_dispatch_ts_JsBrows_93a1b417d4(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363537363635366537343566363436393733373036313734363336383566373437335f7334613733343237323666373737333635373234353736363536653734353337343631373436353566333233373333"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363537363635366537343566363436393733373036313734363336383566373437335f73346137333432373236663737373336353732346336393733373436353665363537323566333633393332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363537363635366537343566363436393733373036313734363336383566373437335f733461373334323732366637373733363537323534363137323637363537343566333833363334"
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, local_t2p_l6144_9758b0dc8d_0, local_t2p_l6145_405c2e9d8b_1):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf"
    with state._heap.frame(state, (local_t2p_l6144_9758b0dc8d_0, local_t2p_l6145_405c2e9d8b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l6144_9758b0dc8d_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l6146_6df6ed4476_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l6146_6df6ed4476_5)
                            value_8 = value_7
                        value_9 = local_t2p_l6145_405c2e9d8b_1.get()
                        _stmt_stack[-1].append(value_9)
                        def value_10():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea(state, _Cell(argument0))
                            def clone():
                                return value_10()
                            return _Function(fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea, invoke, clone, state._function_code(fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea), (state, ))
                        value_11 = _roots.keep(value_10())
                        value_12 = _roots.keep(Type_t2p_rt_browser_event_dispatch_ts_JsBrows_5f9a380c56(value_11, value_4, value_8, value_9))
                        local_t2p_l6147_f02439ded9_12 = _roots.bind(_Cell(value_12))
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
                    value_14 = _roots.keep(local_t2p_l6147_f02439ded9_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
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
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, local_t2p_l6148_1e22ae0579_0, local_t2p_l6149_ff32776877_1, local_t2p_l6150_0d596886d7_2, local_t2p_l6151_4806f7bfc0_3, local_t2p_l6152_3316fbe0cf_4, local_t2p_l6153_b6a48bd946_5):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db, unit_302496467c1c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db = True
    with state._heap.frame(state, (local_t2p_l6148_1e22ae0579_0, local_t2p_l6149_ff32776877_1, local_t2p_l6150_0d596886d7_2, local_t2p_l6151_4806f7bfc0_3, local_t2p_l6152_3316fbe0cf_4, local_t2p_l6153_b6a48bd946_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l6148_1e22ae0579_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                        value_11 = local_t2p_l6149_ff32776877_1.get()
                        value_12 = local_t2p_l6150_0d596886d7_2.get()
                        value_13 = local_t2p_l6151_4806f7bfc0_3.get()
                        value_14 = local_t2p_l6152_3316fbe0cf_4.get()
                        value_15 = local_t2p_l6153_b6a48bd946_5.get()
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l6154_5f0abb6298_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l6154_5f0abb6298_18)
                            value_21 = value_20
                        value_22 = _roots.keep(Type_t2p_rt_browser_event_dispatch_ts_JsBrows_93a1b417d4(False, value_9, value_10, value_8, value_11, value_12, value_13, value_14, value_15, value_16, value_17, 0.0, False, False, False, False, False, "", False, False, value_21))
                        local_t2p_l6155_e420e972f6_22 = _roots.bind(_Cell(value_22))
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
                    value_24 = _roots.keep(local_t2p_l6155_e420e972f6_22)
                    value_25 = value_24
                _roots.operands[0].append(value_25)
                return value_25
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, local_t2p_l6156_68183f923e_0, local_t2p_l6157_8fbd56e0ae_1, local_t2p_l6158_d473dc1cbc_2, local_t2p_l6159_8880325b87_3, local_t2p_l6160_de78fdd05b_4, local_t2p_l6161_3c46e9e0bd_5) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834"
    with state._heap.frame(state, (local_t2p_l6156_68183f923e_0, local_t2p_l6157_8fbd56e0ae_1, local_t2p_l6158_d473dc1cbc_2, local_t2p_l6159_8880325b87_3, local_t2p_l6160_de78fdd05b_4, local_t2p_l6161_3c46e9e0bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6156_68183f923e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6157_8fbd56e0ae_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6158_d473dc1cbc_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6159_8880325b87_3.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6160_de78fdd05b_4.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6161_3c46e9e0bd_5.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_8, value_10, value_13, value_15, value_17, value_19)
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
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, local_t2p_l6162_6ce971f5af_0, local_t2p_l6163_e1f99dd4f8_1, local_t2p_l6164_8ee3013b0f_2, local_t2p_l6165_a45539af59_3, local_t2p_l6166_8c8b711345_4, local_t2p_l6167_05c79c3579_5) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2 = True
    with state._heap.frame(state, (local_t2p_l6162_6ce971f5af_0, local_t2p_l6163_e1f99dd4f8_1, local_t2p_l6164_8ee3013b0f_2, local_t2p_l6165_a45539af59_3, local_t2p_l6166_8c8b711345_4, local_t2p_l6167_05c79c3579_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6168_48b7055b23_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l6168_48b7055b23_6
                            value_9 = local_t2p_l6162_6ce971f5af_0.get()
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
                                    value_18 = local_t2p_l6162_6ce971f5af_0.get()
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = local_t2p_l6168_48b7055b23_6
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
                                    local_t2p_l6169_fe4f8a6a46_25 = value_25
                                    _roots.scopes[-1].append(local_t2p_l6169_fe4f8a6a46_25)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l6169_fe4f8a6a46_25
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                                    value_30 = not (value_29)
                                    value_31 = value_30
                                    if value_30:
                                        value_32 = local_t2p_l6169_fe4f8a6a46_25
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                                        value_35 = local_t2p_l6163_e1f99dd4f8_1.get()
                                        value_36 = value_34 == value_35
                                        value_31 = value_36
                                    value_37 = value_31
                                    if value_31:
                                        value_38 = local_t2p_l6169_fe4f8a6a46_25
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                                        value_41 = local_t2p_l6165_a45539af59_3.get()
                                        value_42 = value_40 == value_41
                                        value_37 = value_42
                                    value_43 = value_37
                                    if value_37:
                                        value_44 = local_t2p_l6169_fe4f8a6a46_25
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l6164_8ee3013b0f_2.get()
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_48, value_51)
                                        value_43 = value_52
                                    if value_43:
                                        def value_53():
                                            nonlocal local_t2p_l6168_48b7055b23_6
                                            with _roots.heap.statement_context:
                                                raise _Return(False)
                                        value_53()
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
                                value_54 = local_t2p_l6168_48b7055b23_6
                                value_55 = value_54 + 1.0
                                local_t2p_l6168_48b7055b23_6 = value_55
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
                value_56 = local_t2p_l6162_6ce971f5af_0.get()
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                _stmt_stack[-1].append(value_58)
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = local_t2p_l6163_e1f99dd4f8_1.get()
                        value_61 = local_t2p_l6164_8ee3013b0f_2.get()
                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                        value_63 = local_t2p_l6165_a45539af59_3.get()
                        value_64 = local_t2p_l6166_8c8b711345_4.get()
                        value_65 = local_t2p_l6167_05c79c3579_5.get()
                        value_66 = Type_t2p_rt_browser_event_dispatch_ts_JsBrows_b9f62feffe(value_60, value_62, value_63, value_64, value_65, False)
                        local_t2p_l6170_feaf94125f_66 = _roots.bind(_Cell(value_66))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = _roots.keep(local_t2p_l6170_feaf94125f_66)
                    value_69 = value_68
                value_70 = value_59.capacity
                try:
                    value_59.cells.append(_Cell(value_69))
                    value_71 = len(value_59.cells)
                    value_59.capacity = value_70 if value_71 <= value_70 else max(value_71, max(1, value_70 * 2))
                    if value_59.capacity != value_70:
                        value_59.owner = object()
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
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, local_t2p_l6171_fb1e164b42_0, local_t2p_l6172_db3d04898b_1, local_t2p_l6173_d6c3a72da5_2, local_t2p_l6174_67ea602436_3) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3 = True
    with state._heap.frame(state, (local_t2p_l6171_fb1e164b42_0, local_t2p_l6172_db3d04898b_1, local_t2p_l6173_d6c3a72da5_2, local_t2p_l6174_67ea602436_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6175_dbdda8ecfe_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l6175_dbdda8ecfe_4
                            value_7 = local_t2p_l6171_fb1e164b42_0.get()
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
                                    value_16 = local_t2p_l6171_fb1e164b42_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                                    if value_18 is None:
                                        raise PortableFault(1, None)
                                    value_19 = value_18.get()
                                    value_20 = local_t2p_l6175_dbdda8ecfe_4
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
                                    local_t2p_l6176_b12b6980a5_23 = _roots.bind(_Cell(value_23))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l6176_b12b6980a5_23.get()
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                                    value_28 = local_t2p_l6172_db3d04898b_1.get()
                                    value_29 = value_27 == value_28
                                    value_30 = value_29
                                    if value_29:
                                        value_31 = local_t2p_l6176_b12b6980a5_23.get()
                                        _stmt_stack[-1].append(value_31)
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                        value_34 = local_t2p_l6174_67ea602436_3.get()
                                        value_35 = value_33 == value_34
                                        value_30 = value_35
                                    value_36 = value_30
                                    if value_30:
                                        value_37 = local_t2p_l6176_b12b6980a5_23.get()
                                        _stmt_stack[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l6173_d6c3a72da5_2.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_41, value_44)
                                        value_36 = value_45
                                    if value_36:
                                        def value_46():
                                            nonlocal local_t2p_l6175_dbdda8ecfe_4
                                            try:
                                                value_47 = None
                                                try:
                                                    value_49 = local_t2p_l6176_b12b6980a5_23.get()
                                                    if value_49 is None:
                                                        raise PortableFault(1, None)
                                                    value_50 = value_49.get()
                                                    value_48 = value_50
                                                except PortableFault as value_51:
                                                    value_47 = value_51
                                                    value_48 = None
                                                if value_47 is not None:
                                                    raise value_47
                                                value_48._cell(5).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_46()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_52 = local_t2p_l6175_dbdda8ecfe_4
                                value_53 = value_52 + 1.0
                                local_t2p_l6175_dbdda8ecfe_4 = value_53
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, local_t2p_l6177_6cb3d8d440_0) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762"
    with state._heap.frame(state, (local_t2p_l6177_6cb3d8d440_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6177_6cb3d8d440_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l6177_6cb3d8d440_0.get()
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
                            value_12 = local_t2p_l6177_6cb3d8d440_0.get()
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, local_t2p_l6178_ae8a41a5e0_0, local_t2p_l6179_b0d0bb147e_1) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9"
    with state._heap.frame(state, (local_t2p_l6178_ae8a41a5e0_0, local_t2p_l6179_b0d0bb147e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l6178_ae8a41a5e0_0.get()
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
                value_8 = local_t2p_l6179_b0d0bb147e_1.get()
                if value_8:
                    try:
                        value_9 = None
                        try:
                            value_11 = local_t2p_l6178_ae8a41a5e0_0.get()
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
def fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055(state, local_t2p_l6180_cb631eba25_0, local_t2p_l6181_e96810e1a3_1, local_t2p_l6182_df633ba02f_2, local_t2p_l6183_db2c3f7764_3, local_t2p_l6184_51e5d57680_4) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_event_dispatch_ts_invoke__4be29db055 = True
    with state._heap.frame(state, (local_t2p_l6180_cb631eba25_0, local_t2p_l6181_e96810e1a3_1, local_t2p_l6182_df633ba02f_2, local_t2p_l6183_db2c3f7764_3, local_t2p_l6184_51e5d57680_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l6185_430745ea10_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l6185_430745ea10_6)
                    value_9 = value_8
                local_t2p_l6186_35fd7a17ea_9 = _roots.bind(_Cell(value_9))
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
                    local_t2p_l6187_14be9e56e7_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l6187_14be9e56e7_10
                            value_13 = local_t2p_l6180_cb631eba25_0.get()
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
                                    value_22 = local_t2p_l6180_cb631eba25_0.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l6187_14be9e56e7_10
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
                                    local_t2p_l6188_1a15824d17_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l6188_1a15824d17_29.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                    value_34 = local_t2p_l6181_e96810e1a3_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                                    value_37 = value_33 == value_36
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l6183_db2c3f7764_3.get()
                                        value_40 = value_39 == 0.0
                                        value_41 = value_40
                                        if not value_40:
                                            value_42 = local_t2p_l6183_db2c3f7764_3.get()
                                            value_43 = value_42 == 1.0
                                            value_44 = value_43
                                            if value_43:
                                                value_45 = local_t2p_l6188_1a15824d17_29.get()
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
                                            value_49 = local_t2p_l6183_db2c3f7764_3.get()
                                            value_50 = value_49 == 2.0
                                            value_51 = value_50
                                            if value_50:
                                                value_52 = local_t2p_l6188_1a15824d17_29.get()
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
                                            nonlocal local_t2p_l6187_14be9e56e7_10
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l6186_35fd7a17ea_9.get()
                                                _stmt_stack[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = local_t2p_l6188_1a15824d17_29.get()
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
                                value_62 = local_t2p_l6187_14be9e56e7_10
                                value_63 = value_62 + 1.0
                                local_t2p_l6187_14be9e56e7_10 = value_63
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
                    value_66 = local_t2p_l6181_e96810e1a3_1.get()
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    value_65 = value_67
                except PortableFault as value_68:
                    value_64 = value_68
                    value_65 = None
                value_69 = local_t2p_l6180_cb631eba25_0.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                if value_64 is not None:
                    raise value_64
                value_65._cell(10).value = _storage._store_722c8d56560652(value_65._cell(10).value, value_72)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_73 = None
                try:
                    value_75 = local_t2p_l6181_e96810e1a3_1.get()
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                value_78 = local_t2p_l6182_df633ba02f_2.get()
                if value_73 is not None:
                    raise value_73
                value_74._cell(11).value = value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_79 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l6189_eaa13f655f_80 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_82 = local_t2p_l6189_eaa13f655f_80
                                        value_83 = local_t2p_l6186_35fd7a17ea_9.get()
                                        if value_83 is None:
                                            raise PortableFault(1, None)
                                        value_84 = value_83.get()
                                        value_85 = len(value_84.cells)
                                        value_86 = int(value_85) & ((1 << 64) - 1)
                                        value_87 = float(value_86)
                                        value_88 = value_82 < value_87
                                        value_89 = value_88
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_89:
                                        break
                                    try:
                                        def value_90():
                                            nonlocal local_t2p_l6189_eaa13f655f_80
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_91 = local_t2p_l6186_35fd7a17ea_9.get()
                                                    if value_91 is None:
                                                        raise PortableFault(1, None)
                                                    value_92 = value_91.get()
                                                    value_93 = local_t2p_l6189_eaa13f655f_80
                                                    value_94 = value_93
                                                    if math.isnan(value_94):
                                                        value_94 = 0
                                                    elif math.isinf(value_94):
                                                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                                    else:
                                                        value_94 = int(value_94)
                                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                                    if value_95 < 0 or value_95 >= len(value_92.cells):
                                                        raise PortableFault(1, None)
                                                    value_96 = value_92.cells[value_95].get()
                                                    local_t2p_l6190_675f53c946_96 = value_96
                                                    _roots.scopes[-1].append(local_t2p_l6190_675f53c946_96)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_98 = local_t2p_l6181_e96810e1a3_1.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    if value_98 is None:
                                                        raise PortableFault(1, None)
                                                    value_99 = value_98.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = (value_99._fields[15].get() if value_99._addressed & (1 << 15) else value_99._fields[15])
                                                    if value_100:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_101 = local_t2p_l6190_675f53c946_96
                                                    if value_101 is None:
                                                        raise PortableFault(1, None)
                                                    value_102 = value_101.get()
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = (value_102._fields[5].get() if value_102._addressed & (1 << 5) else value_102._fields[5])
                                                    if value_103:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_104 = local_t2p_l6190_675f53c946_96
                                                    if value_104 is None:
                                                        raise PortableFault(1, None)
                                                    value_105 = value_104.get()
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = (value_105._fields[3].get() if value_105._addressed & (1 << 3) else value_105._fields[3])
                                                    if value_106:
                                                        try:
                                                            value_107 = None
                                                            try:
                                                                value_109 = local_t2p_l6190_675f53c946_96
                                                                if value_109 is None:
                                                                    raise PortableFault(1, None)
                                                                value_110 = value_109.get()
                                                                value_108 = value_110
                                                            except PortableFault as value_111:
                                                                value_107 = value_111
                                                                value_108 = None
                                                            if value_107 is not None:
                                                                raise value_107
                                                            value_108._cell(5).value = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                                try:
                                                    value_112 = None
                                                    try:
                                                        value_114 = local_t2p_l6181_e96810e1a3_1.get()
                                                        if value_114 is None:
                                                            raise PortableFault(1, None)
                                                        value_115 = value_114.get()
                                                        value_113 = value_115
                                                    except PortableFault as value_116:
                                                        value_112 = value_116
                                                        value_113 = None
                                                    value_117 = local_t2p_l6190_675f53c946_96
                                                    if value_117 is None:
                                                        raise PortableFault(1, None)
                                                    value_118 = value_117.get()
                                                    value_119 = (value_118._fields[4].get() if value_118._addressed & (1 << 4) else value_118._fields[4])
                                                    if value_112 is not None:
                                                        raise value_112
                                                    value_113._cell(13).value = value_119
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_120 = local_t2p_l6180_cb631eba25_0.get()
                                                    _stmt_stack[-1].append(value_120)
                                                    if value_120 is None:
                                                        raise PortableFault(1, None)
                                                    value_121 = value_120.get()
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = (value_121._fields[0].get() if value_121._addressed & (1 << 0) else value_121._fields[0])
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = local_t2p_l6181_e96810e1a3_1.get()
                                                    _stmt_stack[-1].append(value_123)
                                                    if value_123 is None:
                                                        raise PortableFault(1, None)
                                                    value_124 = value_123.get()
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = (value_124._fields[3].get() if value_124._addressed & (1 << 3) else value_124._fields[3])
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                                                    _stmt_stack[-1].append(value_126)
                                                    if value_122 is None:
                                                        raise PortableFault(1, None)
                                                    value_127 = value_122.invoke(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    local_t2p_l6191_89dbb684fc_127 = value_127
                                                    _roots.scopes[-1].append(local_t2p_l6191_89dbb684fc_127)
                                                with _roots.heap.statement_context:
                                                    value_129 = None
                                                    try:
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l6190_675f53c946_96
                                                                if value_131 is None:
                                                                    raise PortableFault(1, None)
                                                                value_132 = value_131.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = _storage._copy_722c8d56560652(value_133, False)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = _Cell(value_134)
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_135)
                                                                if value_136:
                                                                    with _roots.heap.statement_context:
                                                                        value_137 = local_t2p_l6190_675f53c946_96
                                                                        if value_137 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_138 = value_137.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = (value_138._fields[1].get() if value_138._addressed & (1 << 1) else value_138._fields[1])
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = local_t2p_l6180_cb631eba25_0.get()
                                                                        _stmt_stack[-1].append(value_142)
                                                                        if value_142 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_143 = value_142.get()
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = (value_143._fields[1].get() if value_143._addressed & (1 << 1) else value_143._fields[1])
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = _storage._copy_722c8d56560652(value_144, False)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = _Cell(value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_147 = local_t2p_l6181_e96810e1a3_1.get()
                                                                                if value_147 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_148 = value_147.get()
                                                                                value_149 = (value_148._fields[3].get() if value_148._addressed & (1 << 3) else value_148._fields[3])
                                                                                value_150 = _storage._copy_722c8d56560652(value_149, False)
                                                                                value_151 = _Cell(value_150)
                                                                                value_152 = _Vector([value_151], 1)
                                                                                local_t2p_l6192_b66ef28345_152 = _roots.bind(_Cell(value_152))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_154 = _roots.keep(local_t2p_l6192_b66ef28345_152)
                                                                            value_155 = value_154
                                                                        value_156 = _Cell(value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        value_157 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_141, value_146, value_156)
                                                                        _stmt_stack[-1].append(value_157)
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_158 = local_t2p_l6190_675f53c946_96
                                                                            if value_158 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_159 = value_158.get()
                                                                            _stmt_stack[-1].append(value_159)
                                                                            value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                                                            _stmt_stack[-1].append(value_160)
                                                                            value_161 = _storage._copy_722c8d56560652(value_160, False)
                                                                            _stmt_stack[-1].append(value_161)
                                                                            value_162 = _Cell(value_161)
                                                                            _stmt_stack[-1].append(value_162)
                                                                            value_163 = _Cell("handleEvent")
                                                                            _stmt_stack[-1].append(value_163)
                                                                            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, value_163)
                                                                            _stmt_stack[-1].append(value_164)
                                                                            local_t2p_l6193_5989a5b625_164 = value_164
                                                                            _roots.scopes[-1].append(local_t2p_l6193_5989a5b625_164)
                                                                        with _roots.heap.statement_context:
                                                                            value_166 = local_t2p_l6193_5989a5b625_164
                                                                            value_167 = _storage._copy_722c8d56560652(value_166, False)
                                                                            _stmt_stack[-1].append(value_167)
                                                                            value_168 = _Cell(value_167)
                                                                            _stmt_stack[-1].append(value_168)
                                                                            value_169 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_168)
                                                                            value_170 = not (value_169)
                                                                            if value_170:
                                                                                with _roots.heap.statement_context:
                                                                                    value_171 = _Cell("t2p: noncallable EventListener.handleEvent needs its original callback diagnostic")
                                                                                    _stmt_stack[-1].append(value_171)
                                                                                    value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_171)
                                                                                    _stmt_stack[-1].append(value_172)
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_173 = local_t2p_l6193_5989a5b625_164
                                                                            value_174 = _storage._copy_722c8d56560652(value_173, False)
                                                                            _stmt_stack[-1].append(value_174)
                                                                            value_175 = _Cell(value_174)
                                                                            _stmt_stack[-1].append(value_175)
                                                                            value_176 = local_t2p_l6190_675f53c946_96
                                                                            if value_176 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_177 = value_176.get()
                                                                            _stmt_stack[-1].append(value_177)
                                                                            value_178 = (value_177._fields[1].get() if value_177._addressed & (1 << 1) else value_177._fields[1])
                                                                            _stmt_stack[-1].append(value_178)
                                                                            value_179 = _storage._copy_722c8d56560652(value_178, False)
                                                                            _stmt_stack[-1].append(value_179)
                                                                            value_180 = _Cell(value_179)
                                                                            _stmt_stack[-1].append(value_180)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_181 = local_t2p_l6181_e96810e1a3_1.get()
                                                                                    if value_181 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_182 = value_181.get()
                                                                                    value_183 = (value_182._fields[3].get() if value_182._addressed & (1 << 3) else value_182._fields[3])
                                                                                    value_184 = _storage._copy_722c8d56560652(value_183, False)
                                                                                    value_185 = _Cell(value_184)
                                                                                    value_186 = _Vector([value_185], 1)
                                                                                    local_t2p_l6194_e4ec62d29b_186 = _roots.bind(_Cell(value_186))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_188 = _roots.keep(local_t2p_l6194_e4ec62d29b_186)
                                                                                value_189 = value_188
                                                                            value_190 = _Cell(value_189)
                                                                            _stmt_stack[-1].append(value_190)
                                                                            value_191 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_175, value_180, value_190)
                                                                            _stmt_stack[-1].append(value_191)
                                                        except _Thrown as value_130:
                                                            if value_130.type_key == "_exception_722c8d56560652":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l6195_6790356366_191 = _roots.bind(_Cell(value_130.value))
                                                                    with _roots.heap.statement_context:
                                                                        value_193 = local_t2p_l6180_cb631eba25_0.get()
                                                                        _stmt_stack[-1].append(value_193)
                                                                        if value_193 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_194 = value_193.get()
                                                                        _stmt_stack[-1].append(value_194)
                                                                        value_195 = (value_194._fields[3].get() if value_194._addressed & (1 << 3) else value_194._fields[3])
                                                                        _stmt_stack[-1].append(value_195)
                                                                        value_196 = local_t2p_l6195_6790356366_191.get()
                                                                        _stmt_stack[-1].append(value_196)
                                                                        value_197 = _storage._copy_722c8d56560652(value_196, False)
                                                                        _stmt_stack[-1].append(value_197)
                                                                        if value_195 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_198 = value_195.invoke(value_197)
                                                            else:
                                                                raise
                                                    except BaseException as value_130:
                                                        value_129 = value_130
                                                    if not isinstance(value_129, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_129):
                                                                with _roots.heap.statement_context:
                                                                    value_199 = local_t2p_l6180_cb631eba25_0.get()
                                                                    _stmt_stack[-1].append(value_199)
                                                                    if value_199 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_200 = value_199.get()
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = (value_200._fields[0].get() if value_200._addressed & (1 << 0) else value_200._fields[0])
                                                                    _stmt_stack[-1].append(value_201)
                                                                    value_202 = local_t2p_l6191_89dbb684fc_127
                                                                    value_203 = _storage._copy_722c8d56560652(value_202, False)
                                                                    _stmt_stack[-1].append(value_203)
                                                                    if value_201 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_204 = value_201.invoke(value_203)
                                                                    _stmt_stack[-1].append(value_204)
                                                                try:
                                                                    value_205 = None
                                                                    try:
                                                                        value_207 = local_t2p_l6181_e96810e1a3_1.get()
                                                                        if value_207 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_208 = value_207.get()
                                                                        value_206 = value_208
                                                                    except PortableFault as value_209:
                                                                        value_205 = value_209
                                                                        value_206 = None
                                                                    if value_205 is not None:
                                                                        raise value_205
                                                                    value_206._cell(13).value = False
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_210 = local_t2p_l6184_51e5d57680_4.get()
                                                                    _stmt_stack[-1].append(value_210)
                                                                    if value_210 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_211 = value_210.invoke()
                                                        except BaseException as value_130:
                                                            value_129 = value_130
                                                    if value_129 is not None:
                                                        raise value_129
                                        value_90()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_212():
                                            nonlocal local_t2p_l6189_eaa13f655f_80
                                            try:
                                                value_213 = local_t2p_l6189_eaa13f655f_80
                                                value_214 = value_213 + 1.0
                                                local_t2p_l6189_eaa13f655f_80 = value_214
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_212()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                    except _Thrown as value_80:
                        raise
                except BaseException as value_80:
                    value_79 = value_80
                if not isinstance(value_79, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_79):
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_215 = _Vector([], 0)
                                            local_t2p_l6196_0681273044_215 = _roots.bind(_Cell(value_215))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_217 = _roots.keep(local_t2p_l6196_0681273044_215)
                                        value_218 = value_217
                                    local_t2p_l6197_c1412a0da9_218 = _roots.bind(_Cell(value_218))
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
                                        local_t2p_l6198_17311edfc3_219 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_221 = local_t2p_l6198_17311edfc3_219
                                                value_222 = local_t2p_l6180_cb631eba25_0.get()
                                                if value_222 is None:
                                                    raise PortableFault(1, None)
                                                value_223 = value_222.get()
                                                value_224 = (value_223._fields[2].get() if value_223._addressed & (1 << 2) else value_223._fields[2])
                                                if value_224 is None:
                                                    raise PortableFault(1, None)
                                                value_225 = value_224.get()
                                                value_226 = len(value_225.cells)
                                                value_227 = int(value_226) & ((1 << 64) - 1)
                                                value_228 = float(value_227)
                                                value_229 = value_221 < value_228
                                                value_230 = value_229
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_230:
                                                break
                                            try:
                                                def value_231():
                                                    nonlocal local_t2p_l6198_17311edfc3_219
                                                    with _roots.heap.statement_context:
                                                        value_232 = local_t2p_l6180_cb631eba25_0.get()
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
                                                        value_236 = local_t2p_l6198_17311edfc3_219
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
                                                        if value_239 is None:
                                                            raise PortableFault(1, None)
                                                        value_240 = value_239.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = (value_240._fields[5].get() if value_240._addressed & (1 << 5) else value_240._fields[5])
                                                        value_242 = not (value_241)
                                                        if value_242:
                                                            with _roots.heap.statement_context:
                                                                value_243 = local_t2p_l6197_c1412a0da9_218.get()
                                                                _stmt_stack[-1].append(value_243)
                                                                if value_243 is None:
                                                                    raise PortableFault(1, None)
                                                                value_244 = value_243.get()
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = local_t2p_l6180_cb631eba25_0.get()
                                                                _stmt_stack[-1].append(value_245)
                                                                if value_245 is None:
                                                                    raise PortableFault(1, None)
                                                                value_246 = value_245.get()
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = (value_246._fields[2].get() if value_246._addressed & (1 << 2) else value_246._fields[2])
                                                                _stmt_stack[-1].append(value_247)
                                                                if value_247 is None:
                                                                    raise PortableFault(1, None)
                                                                value_248 = value_247.get()
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = local_t2p_l6198_17311edfc3_219
                                                                value_250 = value_249
                                                                if math.isnan(value_250):
                                                                    value_250 = 0
                                                                elif math.isinf(value_250):
                                                                    value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                                                                else:
                                                                    value_250 = int(value_250)
                                                                value_251 = int(value_250) & ((1 << 64) - 1)
                                                                if value_251 < 0 or value_251 >= len(value_248.cells):
                                                                    raise PortableFault(1, None)
                                                                value_252 = value_248.cells[value_251].get()
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = value_244.capacity
                                                                try:
                                                                    value_244.cells.append(_Cell(value_252))
                                                                    value_254 = len(value_244.cells)
                                                                    value_244.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
                                                                    if value_244.capacity != value_253:
                                                                        value_244.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_231()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_255():
                                                    nonlocal local_t2p_l6198_17311edfc3_219
                                                    try:
                                                        value_256 = local_t2p_l6198_17311edfc3_219
                                                        value_257 = value_256 + 1.0
                                                        local_t2p_l6198_17311edfc3_219 = value_257
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_255()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                try:
                                    value_258 = None
                                    try:
                                        value_260 = local_t2p_l6180_cb631eba25_0.get()
                                        if value_260 is None:
                                            raise PortableFault(1, None)
                                        value_261 = value_260.get()
                                        value_259 = value_261
                                    except PortableFault as value_262:
                                        value_258 = value_262
                                        value_259 = None
                                    value_263 = local_t2p_l6197_c1412a0da9_218.get()
                                    if value_258 is not None:
                                        raise value_258
                                    value_259._cell(2).value = value_263
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                    except BaseException as value_80:
                        value_79 = value_80
                if value_79 is not None:
                    raise value_79
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8(state, local_t2p_l6199_e23fdbe53c_0, local_t2p_l6200_3728d71615_1) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_begin_4_1b574ec8a8"
    with state._heap.frame(state, (local_t2p_l6199_e23fdbe53c_0, local_t2p_l6200_3728d71615_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l6199_e23fdbe53c_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l6200_3728d71615_1.get()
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
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                if value_3 is not None:
                    raise value_3
                value_4._cell(9).value = _storage._store_722c8d56560652(value_4._cell(9).value, value_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l6199_e23fdbe53c_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                if value_16 is not None:
                    raise value_16
                value_17._cell(12).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = None
                try:
                    value_23 = local_t2p_l6199_e23fdbe53c_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_22 = value_24
                except PortableFault as value_25:
                    value_21 = value_25
                    value_22 = None
                with _roots.heap.scope_context:
                    try:
                        value_26 = _Vector([], 0)
                        local_t2p_l6201_9e9ad5638a_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l6201_9e9ad5638a_26)
                    value_29 = value_28
                if value_21 is not None:
                    raise value_21
                value_22._cell(20).value = value_29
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
                    local_t2p_l6202_37afa10676_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l6202_37afa10676_29
                            value_32 = local_t2p_l6200_3728d71615_1.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l6199_e23fdbe53c_0.get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[20].get() if value_40._addressed & (1 << 20) else value_40._fields[20])
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l6200_3728d71615_1.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l6202_37afa10676_29
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_44.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_44.cells[value_47].get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                _stmt_stack[-1].append(value_50)
                                value_51 = _storage._copy_722c8d56560652(value_50, False)
                                _stmt_stack[-1].append(value_51)
                                value_52 = value_42.capacity
                                try:
                                    value_42.cells.append(_Cell(value_51))
                                    value_53 = len(value_42.cells)
                                    value_42.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                    if value_42.capacity != value_52:
                                        value_42.owner = object()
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
                                value_54 = local_t2p_l6202_37afa10676_29
                                value_55 = value_54 + 1.0
                                local_t2p_l6202_37afa10676_29 = value_55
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
def fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12(state, local_t2p_l6203_413ec9eed4_0) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_event_dispatch_ts_finish__5c6869bb12 = True
    with state._heap.frame(state, (local_t2p_l6203_413ec9eed4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l6203_413ec9eed4_0.get()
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
                    value_9 = local_t2p_l6203_413ec9eed4_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_12)
                if value_7 is not None:
                    raise value_7
                value_8._cell(10).value = _storage._store_722c8d56560652(value_8._cell(10).value, value_12)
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
                    value_15 = local_t2p_l6203_413ec9eed4_0.get()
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
                    value_20 = local_t2p_l6203_413ec9eed4_0.get()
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
                    value_25 = local_t2p_l6203_413ec9eed4_0.get()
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
                    value_30 = local_t2p_l6203_413ec9eed4_0.get()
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
                    value_35 = local_t2p_l6203_413ec9eed4_0.get()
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
                        local_t2p_l6204_98ec5b9c5f_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l6204_98ec5b9c5f_38)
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, local_t2p_l6205_7804cefe6d_0, local_t2p_l6206_81fd9314b8_1) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821"
    with state._heap.frame(state, (local_t2p_l6205_7804cefe6d_0, local_t2p_l6206_81fd9314b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6206_81fd9314b8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l6205_7804cefe6d_0.get()
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l6207_f8b2ecca90_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l6207_f8b2ecca90_7)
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
                            value_15 = local_t2p_l6206_81fd9314b8_1.get()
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
                                    value_19 = local_t2p_l6205_7804cefe6d_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = local_t2p_l6206_81fd9314b8_1.get()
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
                                value_29 = local_t2p_l6206_81fd9314b8_1.get()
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
                value_32 = local_t2p_l6206_81fd9314b8_1.get()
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670(state, local_t2p_l6208_86c09f50de_0, local_t2p_l6209_35c971d0eb_1, local_t2p_l6210_03ff6ea5c9_2) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670"
    with state._heap.frame(state, (local_t2p_l6208_86c09f50de_0, local_t2p_l6209_35c971d0eb_1, local_t2p_l6210_03ff6ea5c9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6209_35c971d0eb_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l6208_86c09f50de_0.get()
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l6211_e9c476ead8_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l6211_e9c476ead8_8)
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
                            value_16 = local_t2p_l6209_35c971d0eb_1.get()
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
                                    value_20 = local_t2p_l6208_86c09f50de_0.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = local_t2p_l6209_35c971d0eb_1.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l6210_03ff6ea5c9_2.get()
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
                                value_29 = local_t2p_l6209_35c971d0eb_1.get()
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
                value_32 = local_t2p_l6209_35c971d0eb_1.get()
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
def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, local_t2p_l6212_4b5d2f00ab_0, local_t2p_l6213_dc96cee669_1) -> bool:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b = True
    with state._heap.frame(state, (local_t2p_l6212_4b5d2f00ab_0, local_t2p_l6213_dc96cee669_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6212_4b5d2f00ab_0.get()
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
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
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
                value_11 = local_t2p_l6213_dc96cee669_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6212_4b5d2f00ab_0.get()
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
                                value_18 = local_t2p_l6212_4b5d2f00ab_0.get()
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                value_20 = len(value_19.cells)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                value_22 = float(value_21)
                                value_23 = value_22 - 1.0
                                local_t2p_l6214_0b9959b441_23 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_25 = local_t2p_l6214_0b9959b441_23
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
                                            nonlocal local_t2p_l6214_0b9959b441_23
                                            with _roots.heap.statement_context:
                                                value_29 = local_t2p_l6213_dc96cee669_1.get()
                                                _stmt_stack[-1].append(value_29)
                                                if value_29 is None:
                                                    raise PortableFault(1, None)
                                                value_30 = value_29.get()
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = (value_30._fields[16].get() if value_30._addressed & (1 << 16) else value_30._fields[16])
                                                value_32 = not (value_31)
                                                if value_32:
                                                    with _roots.heap.statement_context:
                                                        value_33 = local_t2p_l6212_4b5d2f00ab_0.get()
                                                        _stmt_stack[-1].append(value_33)
                                                        if value_33 is None:
                                                            raise PortableFault(1, None)
                                                        value_34 = value_33.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = local_t2p_l6214_0b9959b441_23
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
                                                        value_40 = local_t2p_l6213_dc96cee669_1.get()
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
                                            nonlocal local_t2p_l6214_0b9959b441_23
                                            try:
                                                value_49 = local_t2p_l6214_0b9959b441_23
                                                value_50 = value_49 - 1.0
                                                local_t2p_l6214_0b9959b441_23 = value_50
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
                            value_51 = local_t2p_l6213_dc96cee669_1.get()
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
                                    value_55 = local_t2p_l6212_4b5d2f00ab_0.get()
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
                                    value_61 = local_t2p_l6213_dc96cee669_1.get()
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
                            value_69 = local_t2p_l6213_dc96cee669_1.get()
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
                                    value_73 = local_t2p_l6212_4b5d2f00ab_0.get()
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
                                    value_79 = local_t2p_l6213_dc96cee669_1.get()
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
                            value_87 = local_t2p_l6213_dc96cee669_1.get()
                            _stmt_stack[-1].append(value_87)
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_88 = value_87.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = (value_88._fields[5].get() if value_88._addressed & (1 << 5) else value_88._fields[5])
                            if value_89:
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l6215_f7f59dc81c_89 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_91 = local_t2p_l6215_f7f59dc81c_89
                                                value_92 = local_t2p_l6212_4b5d2f00ab_0.get()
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
                                                    nonlocal local_t2p_l6215_f7f59dc81c_89
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l6213_dc96cee669_1.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        if value_100 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_100.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = (value_101._fields[16].get() if value_101._addressed & (1 << 16) else value_101._fields[16])
                                                        value_103 = not (value_102)
                                                        if value_103:
                                                            with _roots.heap.statement_context:
                                                                value_104 = local_t2p_l6212_4b5d2f00ab_0.get()
                                                                _stmt_stack[-1].append(value_104)
                                                                if value_104 is None:
                                                                    raise PortableFault(1, None)
                                                                value_105 = value_104.get()
                                                                _stmt_stack[-1].append(value_105)
                                                                value_106 = local_t2p_l6215_f7f59dc81c_89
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
                                                                value_111 = local_t2p_l6213_dc96cee669_1.get()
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
                                                    nonlocal local_t2p_l6215_f7f59dc81c_89
                                                    try:
                                                        value_120 = local_t2p_l6215_f7f59dc81c_89
                                                        value_121 = value_120 + 1.0
                                                        local_t2p_l6215_f7f59dc81c_89 = value_121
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
                                value_122 = local_t2p_l6213_dc96cee669_1.get()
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
                value_125 = local_t2p_l6213_dc96cee669_1.get()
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

def fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2(state, local_t2p_l6216_e3f5550d7e_0) -> None:
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2"
    with state._heap.frame(state, (local_t2p_l6216_e3f5550d7e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6217_a38fa8112f_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l6217_a38fa8112f_1
                            value_4 = local_t2p_l6216_e3f5550d7e_0.get()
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
                                    value_15 = local_t2p_l6216_e3f5550d7e_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l6217_a38fa8112f_1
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
                                value_25 = local_t2p_l6217_a38fa8112f_1
                                value_26 = value_25 + 1.0
                                local_t2p_l6217_a38fa8112f_1 = value_26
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
                    value_29 = local_t2p_l6216_e3f5550d7e_0.get()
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
                        local_t2p_l6218_e0c20059d9_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l6218_e0c20059d9_32)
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
def fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea(state, local_t2p_l6219_5f016e8350_0):
    "Generated function: fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea"
    global _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_event_dispatch_ts_t2p_sta_eb0ffec6ea = True
    with state._heap.frame(state, (local_t2p_l6219_5f016e8350_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
