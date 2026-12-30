# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_focus_ts_FocusData_867____c671daf509(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s466f637573446174615f383637"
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

class Type_t2p_rt_browser_focus_ts_JsBrowserFocus_1_7d921c66e8(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s4a7342726f77736572466f6375735f31323134"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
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
    def _slot_request_1f58b9145b(self):
        return self._cell(7)

class Type_t2p_rt_browser_focus_ts_EditorDetails_80_196411d38a(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f666f6375735f7473_s456469746f7244657461696c735f38303432"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(1)

    @property
    def _slot_composing_e2d4e951bf(self):
        return self._cell(2)

    @property
    def _slot_inputType_7a58b32447(self):
        return self._cell(3)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(4)

    @property
    def _slot_detail_9c0211c51d(self):
        return self._cell(5)

_linked_fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32 = False
def fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32"
    global _linked_fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_3 = local_t2p_l2_2f5406a576_1.get()
                        value_4 = value_3 >= 0.0
                        value_5 = value_4
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_5:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l2_2f5406a576_1.get()
                            value_7 = value_6 == 0.0
                            if value_7:
                                try:
                                    return True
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
                            value_8 = local_t2p_l1_135d58562b_0.get()
                            _stmt_stack[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            _stmt_stack[-1].append(value_9)
                            value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                            _stmt_stack[-1].append(value_10)
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l2_2f5406a576_1.get()
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_15, value_17)
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[5].get() if value_19._addressed & (1 << 5) else value_19._fields[5])
                            local_t2p_l2_2f5406a576_1.value = value_20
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
                        pass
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
            try:
                return False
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

_linked_fn_t2p_rt_browser_focus_ts_active_1647____968b211c09 = False
def fn_t2p_rt_browser_focus_ts_active_1647____968b211c09(state, local_t2p_l3_4724bf89c3_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_active_1647____968b211c09"
    global _linked_fn_t2p_rt_browser_focus_ts_active_1647____968b211c09, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_active_1647____968b211c09:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_active_1647____968b211c09 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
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
                value_7 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 >= 0.0
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3_4724bf89c3_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l3_4724bf89c3_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32(state, value_13, value_17)
                    value_11 = value_18
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_24, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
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
                value_30 = local_t2p_l3_4724bf89c3_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                local_t2p_l4_683efe3e44_36 = value_36
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l4_683efe3e44_36
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("html")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_39, value_40, value_41)
                local_t2p_l5_b0cb50bf84_42 = value_42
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
                value_44 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l5_b0cb50bf84_42
                value_51 = value_50 < 0.0
                if value_51:
                    value_53 = -(1.0)
                    value_52 = value_53
                else:
                    value_54 = local_t2p_l4_683efe3e44_36
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l5_b0cb50bf84_42
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell("body")
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_55, value_57, value_58)
                    value_52 = value_59
                value_60 = _Cell(value_52)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_49, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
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

_linked_fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a = False
def fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a"
    global _linked_fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7_cf2c831fd4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l6_67104717c4_0.get()
                            _stmt_stack[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l7_cf2c831fd4_1.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_focus_ts_missing_1174____e3d033c273.get()
                            _stmt_stack[-1].append(value_11)
                            if not isinstance(value_8, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                            value_12 = _roots.keep(value_8.entries.get(id(value_10)))
                            if value_12 is None:
                                value_13 = value_11
                            else:
                                value_13 = value_12[1]
                            value_14 = _roots.keep(value_13)
                            local_t2p_l8_73d7c64049_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l8_73d7c64049_14)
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
                            value_16 = local_t2p_l8_73d7c64049_14
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_20 != 0.0
                            if value_21:
                                try:
                                    value_22 = local_t2p_l8_73d7c64049_14
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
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
                                    value_26 = value_23.cells[value_25].get()
                                    _roots.operands[0].append(value_26)
                                    return value_26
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
                value_27 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_867____c671daf509(value_29, value_30))
                        local_t2p_l9_48b1474cb7_31 = _roots.bind(_Cell(value_31))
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
                    value_33 = _roots.keep(local_t2p_l9_48b1474cb7_31)
                    value_34 = value_33
                _roots.operands[0].append(value_34)
                return value_34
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

_linked_fn_t2p_rt_browser_focus_ts_event_2270____5224257898 = False
def fn_t2p_rt_browser_focus_ts_event_2270____5224257898(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_event_2270____5224257898"
    global _linked_fn_t2p_rt_browser_focus_ts_event_2270____5224257898, unit_557cc4ea44b0, unit_6ae9d39a37b1
    if not _linked_fn_t2p_rt_browser_focus_ts_event_2270____5224257898:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        _linked_fn_t2p_rt_browser_focus_ts_event_2270____5224257898 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("FocusEvent")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l12_ce5cecb714_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12_ce5cecb714_2.get()
                value_13 = value_12 == "focusin"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l12_ce5cecb714_2.get()
                    value_16 = value_15 == "focusout"
                    value_14 = value_16
                value_17 = _Cell(value_14)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_8, value_9, value_11, value_17, value_18, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l14_1e0578a88a_21 = value_21
                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_21)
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
                        value_23 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l13_7c5e0b83ce_3.get()
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                        _stmt_stack[-1].append(value_36)
                        value_37 = _roots.keep(Type_t2p_rt_browser_focus_ts_FocusData_867____c671daf509(value_31, value_36))
                        local_t2p_l15_c11a0aeb31_37 = _roots.bind(_Cell(value_37))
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
                    value_39 = _roots.keep(local_t2p_l15_c11a0aeb31_37)
                    value_40 = value_39
                local_t2p_l16_0ee134e0ea_40 = value_40
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_40)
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
                        value_42 = local_t2p_l16_0ee134e0ea_40
                        value_43 = _Cell(value_42)
                        value_44 = _Vector([value_43], 1)
                        local_t2p_l17_abcbcd630c_44 = _roots.bind(_Cell(value_44))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l17_abcbcd630c_44)
                    value_47 = value_46
                local_t2p_l18_8601e4b9fd_47 = value_47
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_47)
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
                value_49 = local_t2p_l14_1e0578a88a_21
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                _stmt_stack[-1].append(value_51)
                value_52 = value_51.tag
                value_53 = value_52 == 7
                if value_53:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l14_1e0578a88a_21
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                        _stmt_stack[-1].append(value_59)
                        if value_59.tag != 7:
                            raise PortableFault(1, None)
                        value_60 = value_59._read(0)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l18_8601e4b9fd_47
                        if not isinstance(value_56, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_56.check(state._heap, value_60, 1, "t2p: invalid weak-table handle")
                        value_56.set_entry(value_60, value_61)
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
                value_62 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_66)
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l11_3de17e38ad_1.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_71, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l14_1e0578a88a_21
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_65, value_75, value_77)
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: document focus owner is retired")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
                        _stmt_stack[-1].append(value_8)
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
                        raise _Return(None)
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
                value_9 = local_t2p_l20_414de710bd_1.get()
                value_10 = -(1.0)
                value_11 = value_9 < value_10
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l20_414de710bd_1.get()
                    if 1.0 == 0.0:
                        value_14 = float('nan')
                    else:
                        try:
                            value_14 = math.fmod(value_13, 1.0)
                        except ValueError:
                            value_14 = float('nan')
                    value_15 = value_14 != 0.0
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: native focus selection requires an owned element index or no element")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_16)
                        _stmt_stack[-1].append(value_17)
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
                        raise _Return(None)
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
                value_18 = local_t2p_l20_414de710bd_1.get()
                value_19 = value_18 >= 0.0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l19_4c1a73dcb3_0.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l20_414de710bd_1.get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32(state, value_22, value_24)
                    value_26 = not (value_25)
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l19_4c1a73dcb3_0.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l20_414de710bd_1.get()
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                        value_41 = value_40 == ""
                        value_27 = value_41
                    value_20 = value_27
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_42 = _Cell("t2p: native focus selection must name a connected element")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_42)
                        _stmt_stack[-1].append(value_43)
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
                        raise _Return(None)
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
                value_44 = local_t2p_l20_414de710bd_1.get()
                value_45 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                value_48 = value_44 == value_47
                if value_48:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
                value_49 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("t2p: reentrant focus selection requires its native transition protocol")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_52)
                        _stmt_stack[-1].append(value_53)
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
                        raise _Return(None)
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
                value_54 = None
                try:
                    value_56 = local_t2p_l19_4c1a73dcb3_0.get()
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    value_55 = value_57
                except PortableFault as value_58:
                    value_54 = value_58
                    value_55 = None
                if value_54 is not None:
                    raise value_54
                value_55._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = None
                try:
                    try:
                        try:
                            value_61 = local_t2p_l19_4c1a73dcb3_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                            local_t2p_l21_5df930dc86_63 = value_63
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_65 = None
                            try:
                                value_67 = local_t2p_l19_4c1a73dcb3_0.get()
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                value_66 = value_68
                            except PortableFault as value_69:
                                value_65 = value_69
                                value_66 = None
                            value_70 = -(1.0)
                            if value_65 is not None:
                                raise value_65
                            value_66._cell(1).value = value_70
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l19_4c1a73dcb3_0.get()
                            _stmt_stack[-1].append(value_71)
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                            value_74 = value_73
                            if value_73:
                                value_75 = local_t2p_l21_5df930dc86_63
                                value_76 = value_75 >= 0.0
                                value_74 = value_76
                            if value_74:
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l19_4c1a73dcb3_0.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l21_5df930dc86_63
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("blur")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l20_414de710bd_1.get()
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = fn_t2p_rt_browser_focus_ts_event_2270____5224257898(state, value_78, value_80, value_81, value_83)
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
                                    value_85 = local_t2p_l19_4c1a73dcb3_0.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l21_5df930dc86_63
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell("focusout")
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l20_414de710bd_1.get()
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = fn_t2p_rt_browser_focus_ts_event_2270____5224257898(state, value_86, value_88, value_89, value_91)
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
                            value_93 = local_t2p_l20_414de710bd_1.get()
                            value_94 = value_93 >= 0.0
                            value_95 = value_94
                            if value_94:
                                value_96 = local_t2p_l19_4c1a73dcb3_0.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l20_414de710bd_1.get()
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = fn_t2p_rt_browser_focus_ts_connected_1471___e028ff0a32(state, value_97, value_99)
                                value_101 = not (value_100)
                                value_95 = value_101
                            if value_95:
                                _stmt_stack.append([])
                                try:
                                    raise _Return(None)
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
                            value_102 = None
                            try:
                                value_104 = local_t2p_l19_4c1a73dcb3_0.get()
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                value_103 = value_105
                            except PortableFault as value_106:
                                value_102 = value_106
                                value_103 = None
                            value_107 = local_t2p_l20_414de710bd_1.get()
                            if value_102 is not None:
                                raise value_102
                            value_103._cell(1).value = value_107
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_108 = local_t2p_l19_4c1a73dcb3_0.get()
                            _stmt_stack[-1].append(value_108)
                            if value_108 is None:
                                raise PortableFault(1, None)
                            value_109 = value_108.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = (value_109._fields[2].get() if value_109._addressed & (1 << 2) else value_109._fields[2])
                            value_111 = value_110
                            if value_110:
                                value_112 = local_t2p_l20_414de710bd_1.get()
                                value_113 = value_112 >= 0.0
                                value_111 = value_113
                            if value_111:
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l19_4c1a73dcb3_0.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l20_414de710bd_1.get()
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("focus")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l21_5df930dc86_63
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = fn_t2p_rt_browser_focus_ts_event_2270____5224257898(state, value_115, value_117, value_118, value_120)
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
                                    value_122 = local_t2p_l19_4c1a73dcb3_0.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l20_414de710bd_1.get()
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell("focusin")
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l21_5df930dc86_63
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = fn_t2p_rt_browser_focus_ts_event_2270____5224257898(state, value_123, value_125, value_126, value_128)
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
                    except _Thrown as value_60:
                        raise
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            try:
                                value_130 = None
                                try:
                                    value_132 = local_t2p_l19_4c1a73dcb3_0.get()
                                    if value_132 is None:
                                        raise PortableFault(1, None)
                                    value_133 = value_132.get()
                                    value_131 = value_133
                                except PortableFault as value_134:
                                    value_130 = value_134
                                    value_131 = None
                                if value_130 is not None:
                                    raise value_130
                                value_131._cell(4).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l22_ac72df1520_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 >= 0.0
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: document focus host is already bound")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
                        _stmt_stack[-1].append(value_13)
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
                value_14 = None
                try:
                    value_16 = local_t2p_l22_ac72df1520_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                if value_14 is not None:
                    raise value_14
                value_15._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l22_ac72df1520_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l23_70c7383ef8_1.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = None
                try:
                    value_27 = local_t2p_l22_ac72df1520_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l24_80c640f929_2.get()
                if value_25 is not None:
                    raise value_25
                value_26._cell(7).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e = False
def fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e(state, local_t2p_l25_e68f9c066f_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserFocus_4_0db9a9301e = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l25_e68f9c066f_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = -(1.0)
                        value_4 = _roots.keep(_WeakMap(state._heap))
                        def value_5():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_browser_focus_ts_JsBrowserFocus_1_7d921c66e8(value_2, value_3, False, False, False, True, value_4, value_6))
                        local_t2p_l26_3953cfda15_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l26_3953cfda15_7)
                    value_10 = value_9
                local_t2p_l27_bbe1d21ecf_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l25_e68f9c066f_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                local_t2p_l28_fa5f01525c_14 = _roots.bind(_Cell(value_14))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("Document")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_17, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("activeElement")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("get")
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_21, value_22, value_23, value_24, value_35)
                _stmt_stack[-1].append(value_36)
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
                value_37 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("Document")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("hasFocus")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("value")
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_42, value_43, value_44, value_45, value_56)
                _stmt_stack[-1].append(value_57)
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
                        value_58 = _Cell("HTMLElement")
                        value_59 = _Cell("SVGElement")
                        value_60 = _Vector([value_58, value_59], 2)
                        local_t2p_l29_4c5d1997b2_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l29_4c5d1997b2_60)
                    value_63 = value_62
                local_t2p_l30_f4b3324412_63 = value_63
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_63)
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
                    local_t2p_l31_c45a39a612_64 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_66 = local_t2p_l31_c45a39a612_64
                            value_67 = local_t2p_l30_f4b3324412_63
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            value_69 = len(value_68.cells)
                            value_70 = int(value_69) & ((1 << 64) - 1)
                            value_71 = float(value_70)
                            value_72 = value_66 < value_71
                            value_73 = value_72
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_73:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_74 = local_t2p_l30_f4b3324412_63
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    value_76 = local_t2p_l31_c45a39a612_64
                                    value_77 = value_76
                                    if math.isnan(value_77):
                                        value_77 = 0
                                    elif math.isinf(value_77):
                                        value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                    else:
                                        value_77 = int(value_77)
                                    value_78 = int(value_77) & ((1 << 64) - 1)
                                    if value_78 < 0 or value_78 >= len(value_75.cells):
                                        raise PortableFault(1, None)
                                    value_79 = value_75.cells[value_78].get()
                                    local_t2p_l32_adacdc6612_79 = value_79
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l28_fa5f01525c_14.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l32_adacdc6612_79
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(True)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_82, value_84, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    local_t2p_l33_2273933e52_86 = _roots.bind(_Cell(value_86))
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
                                        local_t2p_l34_ff37ecc8ca_87 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_89 = local_t2p_l34_ff37ecc8ca_87
                                                value_90 = value_89 < 2.0
                                                value_91 = value_90
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_91:
                                                break
                                            try:
                                                def value_92():
                                                    nonlocal local_t2p_l31_c45a39a612_64, local_t2p_l32_adacdc6612_79, local_t2p_l34_ff37ecc8ca_87
                                                    with _roots.heap.statement_context:
                                                        value_93 = local_t2p_l34_ff37ecc8ca_87
                                                        value_94 = value_93 == 0.0
                                                        if value_94:
                                                            value_95 = "focus"
                                                        else:
                                                            value_95 = "blur"
                                                        local_t2p_l35_b2aa569bbd_95 = value_95
                                                    with _roots.heap.statement_context:
                                                        value_97 = local_t2p_l33_2273933e52_86.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l32_adacdc6612_79
                                                        value_100 = value_99 + ".prototype"
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = local_t2p_l35_b2aa569bbd_95
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell("value")
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = local_t2p_l27_bbe1d21ecf_10.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l28_fa5f01525c_14.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = local_t2p_l32_adacdc6612_79
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = local_t2p_l35_b2aa569bbd_95
                                                        value_112 = _Cell(value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        def value_113(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_114 = capture0.get()
                                                                value_115 = _Cell(value_114)
                                                                value_116 = capture1.get()
                                                                value_117 = _Cell(value_116)
                                                                value_118 = capture2.get()
                                                                value_119 = _Cell(value_118)
                                                                value_120 = capture3.get()
                                                                value_121 = _Cell(value_120)
                                                                return value_113(value_115, value_117, value_119, value_121)
                                                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358), (state, capture0, capture1, capture2, capture3,))
                                                        value_122 = _roots.keep(value_113(value_106, value_108, value_110, value_112))
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_98, value_101, value_103, value_104, value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                value_92()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_125():
                                                    nonlocal local_t2p_l31_c45a39a612_64, local_t2p_l32_adacdc6612_79, local_t2p_l34_ff37ecc8ca_87
                                                    try:
                                                        value_126 = local_t2p_l34_ff37ecc8ca_87
                                                        value_127 = value_126 + 1.0
                                                        local_t2p_l34_ff37ecc8ca_87 = value_127
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_125()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_128 = local_t2p_l31_c45a39a612_64
                                value_129 = value_128 + 1.0
                                local_t2p_l31_c45a39a612_64 = value_129
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("FocusEvent")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(True)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_131, value_132, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("FocusEvent.prototype")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("relatedTarget")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("get")
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                def value_141(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_d92351aab6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_142 = capture0.get()
                        value_143 = _Cell(value_142)
                        return value_141(value_143)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_d92351aab6, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_d92351aab6), (state, capture0,))
                value_144 = _roots.keep(value_141(value_140))
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_135, value_136, value_137, value_138, value_145)
                _stmt_stack[-1].append(value_146)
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
                value_147 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44(state, value_148)
                _stmt_stack[-1].append(value_149)
                local_t2p_l36_817f2a98e4_149 = value_149
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_149)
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
                value_151 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("UIEvent")
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(True)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_152, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("UIEvent.prototype")
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell("view")
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("get")
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l36_817f2a98e4_149
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                def value_164(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_69_9c775a62a1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_165 = capture0.get()
                        value_166 = _Cell(value_165)
                        value_167 = capture1.get()
                        value_168 = value_167.clone() if value_167 is not None else None
                        value_169 = _Cell(value_168)
                        return value_164(value_166, value_169)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_69_9c775a62a1, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_69_9c775a62a1), (state, capture0, capture1,))
                value_170 = _roots.keep(value_164(value_161, value_163))
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_156, value_157, value_158, value_159, value_171)
                _stmt_stack[-1].append(value_172)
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
                value_173 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("UIEvent")
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(True)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_174, value_175, value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("UIEvent.prototype")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("detail")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("get")
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l36_817f2a98e4_149
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                def value_186(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_187 = capture0.get()
                        value_188 = _Cell(value_187)
                        value_189 = capture1.get()
                        value_190 = value_189.clone() if value_189 is not None else None
                        value_191 = _Cell(value_190)
                        return value_186(value_188, value_191)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28), (state, capture0, capture1,))
                value_192 = _roots.keep(value_186(value_183, value_185))
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_178, value_179, value_180, value_181, value_193)
                _stmt_stack[-1].append(value_194)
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
                value_195 = local_t2p_l28_fa5f01525c_14.get()
                if value_195 is None:
                    raise PortableFault(1, None)
                value_196 = value_195.get()
                value_197 = (value_196._fields[0].get() if value_196._addressed & (1 << 0) else value_196._fields[0])
                if value_197 is None:
                    raise PortableFault(1, None)
                value_198 = value_197.get()
                value_199 = (value_198._fields[7].get() if value_198._addressed & (1 << 7) else value_198._fields[7])
                local_t2p_l37_91a9f6584d_199 = value_199
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_199)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = None
                try:
                    value_203 = local_t2p_l28_fa5f01525c_14.get()
                    _stmt_stack[-1].append(value_203)
                    if value_203 is None:
                        raise PortableFault(1, None)
                    value_204 = value_203.get()
                    _stmt_stack[-1].append(value_204)
                    value_205 = (value_204._fields[0].get() if value_204._addressed & (1 << 0) else value_204._fields[0])
                    _stmt_stack[-1].append(value_205)
                    if value_205 is None:
                        raise PortableFault(1, None)
                    value_206 = value_205.get()
                    _stmt_stack[-1].append(value_206)
                    value_202 = value_206
                except PortableFault as value_207:
                    value_201 = value_207
                    value_202 = None
                value_208 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = local_t2p_l37_91a9f6584d_199
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                def value_214(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_215 = capture0.get()
                        value_216 = _Cell(value_215)
                        value_217 = capture1.get()
                        value_218 = _Cell(value_217)
                        value_219 = capture2.get()
                        value_220 = value_219.clone() if value_219 is not None else None
                        value_221 = _Cell(value_220)
                        return value_214(value_216, value_218, value_221)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f), (state, capture0, capture1, capture2,))
                value_222 = _roots.keep(value_214(value_209, value_211, value_213))
                if value_201 is not None:
                    raise value_201
                value_202._cell(7).value = value_222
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
                value_223 = local_t2p_l28_fa5f01525c_14.get()
                if value_223 is None:
                    raise PortableFault(1, None)
                value_224 = value_223.get()
                value_225 = (value_224._fields[0].get() if value_224._addressed & (1 << 0) else value_224._fields[0])
                if value_225 is None:
                    raise PortableFault(1, None)
                value_226 = value_225.get()
                value_227 = (value_226._fields[6].get() if value_226._addressed & (1 << 6) else value_226._fields[6])
                local_t2p_l38_1ba6fabe56_227 = value_227
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_227)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_229 = None
                try:
                    value_231 = local_t2p_l28_fa5f01525c_14.get()
                    _stmt_stack[-1].append(value_231)
                    if value_231 is None:
                        raise PortableFault(1, None)
                    value_232 = value_231.get()
                    _stmt_stack[-1].append(value_232)
                    value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                    _stmt_stack[-1].append(value_233)
                    if value_233 is None:
                        raise PortableFault(1, None)
                    value_234 = value_233.get()
                    _stmt_stack[-1].append(value_234)
                    value_230 = value_234
                except PortableFault as value_235:
                    value_229 = value_235
                    value_230 = None
                value_236 = local_t2p_l27_bbe1d21ecf_10.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = local_t2p_l28_fa5f01525c_14.get()
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l38_1ba6fabe56_227
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                def value_242(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_243 = capture0.get()
                        value_244 = _Cell(value_243)
                        value_245 = capture1.get()
                        value_246 = _Cell(value_245)
                        value_247 = capture2.get()
                        value_248 = value_247.clone() if value_247 is not None else None
                        value_249 = _Cell(value_248)
                        return value_242(value_244, value_246, value_249)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6), (state, capture0, capture1, capture2,))
                value_250 = _roots.keep(value_242(value_237, value_239, value_241))
                if value_229 is not None:
                    raise value_229
                value_230._cell(6).value = value_250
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
                value_251 = local_t2p_l27_bbe1d21ecf_10.get()
                _roots.operands[0].append(value_251)
                return value_251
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

def fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_3b73b63766(state, local_t2p_l39_f5e4bdac94_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserFocusRe_3b73b63766"
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l39_f5e4bdac94_0.get()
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
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l39_f5e4bdac94_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = -(1.0)
                if value_7 is not None:
                    raise value_7
                value_8._cell(1).value = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l39_f5e4bdac94_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = _roots.keep(_WeakMap(state._heap))
                if value_13 is not None:
                    raise value_13
                value_14._cell(6).value = value_18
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

_linked_fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a = False
def fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a"
    global _linked_fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l40_8779ef86a9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    value_7 = local_t2p_l40_8779ef86a9_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = local_t2p_l41_2e65edf862_1.get()
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_10)
                    _stmt_stack[-1].append(value_11)
                    value_6 = value_11
                else:
                    value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_12)
                    value_6 = value_12
                _roots.operands[0].append(value_6)
                return value_6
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

def fn_t2p_rt_browser_focus_ts_inputOperation_8_d6054001dc(state, local_t2p_l42_cf6373f4d7_0) -> str:
    "Generated function: fn_t2p_rt_browser_focus_ts_inputOperation_8_d6054001dc"
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = [_Cell(item) for item in ("insertText", "insertLineBreak", "insertParagraph", "insertOrderedList", "insertUnorderedList", "insertHorizontalRule", "insertFromPaste", "insertFromDrop", "insertFromYank", "insertReplacementText", "insertCompositionText", "insertLink", "deleteWordBackward", "deleteWordForward", "deleteSoftLineBackward", "deleteSoftLineForward", "deleteHardLineBackward", "deleteHardLineForward", "deleteContentBackward", "deleteContentForward", "deleteByCut", "deleteByDrag", "historyUndo", "historyRedo", "formatBold", "formatItalic", "formatUnderline", "formatStrikeThrough", "formatSuperscript", "formatSubscript", "formatJustifyCenter", "formatJustifyFull", "formatJustifyRight", "formatJustifyLeft", "formatIndent", "formatOutdent", "formatRemove", "formatSetBlockTextDirection",)]
                        value_3 = _Vector(value_2, 38)
                        local_t2p_l43_afdf41e8b9_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l43_afdf41e8b9_3)
                    value_6 = value_5
                local_t2p_l44_98e87f3811_6 = value_6
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_6)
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
                    local_t2p_l45_43479e4ff3_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l45_43479e4ff3_7
                            value_10 = local_t2p_l44_98e87f3811_6
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l42_cf6373f4d7_0.get()
                                value_18 = local_t2p_l44_98e87f3811_6
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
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
                                value_23 = value_19.cells[value_22].get()
                                value_24 = value_17 == value_23
                                if value_24:
                                    try:
                                        value_25 = local_t2p_l42_cf6373f4d7_0.get()
                                        return value_25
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_26 = local_t2p_l45_43479e4ff3_7
                                value_27 = value_26 + 1.0
                                local_t2p_l45_43479e4ff3_7 = value_27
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
            try:
                return ""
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

_linked_fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44 = False
def fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44(state, local_t2p_l46_1d7e83e9bb_0):
    "Generated function: fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44"
    global _linked_fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_focus_ts_editorEvents_915_d7b9871a44 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l46_1d7e83e9bb_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                local_t2p_l47_e24738c294_4 = value_4
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l48_6e13c3f6c3_6 = _roots.bind(_Cell(value_6))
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
                value_8 = local_t2p_l48_6e13c3f6c3_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_93_b25840ae9e(state, capture0, _Cell(argument1))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        return value_10(value_12)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_93_b25840ae9e, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_93_b25840ae9e), (state, capture0,))
                value_13 = _roots.keep(value_10(value_9))
                local_t2p_l49_dfa465f779_13 = _roots.bind(_Cell(value_13))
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
                        value_15 = _Cell("InputEvent")
                        value_16 = _Cell("CompositionEvent")
                        value_17 = _Vector([value_15, value_16], 2)
                        local_t2p_l50_a93244f920_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l50_a93244f920_17)
                    value_20 = value_19
                local_t2p_l51_495981ac44_20 = value_20
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_20)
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
                    local_t2p_l52_4223434bf1_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l52_4223434bf1_21
                            value_24 = local_t2p_l51_495981ac44_20
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = local_t2p_l51_495981ac44_20
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    value_33 = local_t2p_l52_4223434bf1_21
                                    value_34 = value_33
                                    if math.isnan(value_34):
                                        value_34 = 0
                                    elif math.isinf(value_34):
                                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                    else:
                                        value_34 = int(value_34)
                                    value_35 = int(value_34) & ((1 << 64) - 1)
                                    if value_35 < 0 or value_35 >= len(value_32.cells):
                                        raise PortableFault(1, None)
                                    value_36 = value_32.cells[value_35].get()
                                    local_t2p_l53_5fc9cb59f5_36 = value_36
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_38 = local_t2p_l53_5fc9cb59f5_36
                                    value_39 = value_38 == "InputEvent"
                                    local_t2p_l54_0591951947_39 = value_39
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l47_e24738c294_4
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l53_5fc9cb59f5_36
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(False)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_42, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l55_88de113ff7_46 = _roots.bind(_Cell(value_46))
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
                                    value_48 = local_t2p_l47_e24738c294_4
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l53_5fc9cb59f5_36
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(True)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_49, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    local_t2p_l56_3eec12e389_53 = _roots.bind(_Cell(value_53))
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
                                    value_55 = local_t2p_l53_5fc9cb59f5_36
                                    value_56 = "Failed to construct '" + value_55
                                    value_57 = value_56 + "': "
                                    local_t2p_l57_b6d032597d_57 = value_57
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l55_88de113ff7_46.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = value_59.tag
                                    value_61 = value_60 == 7
                                    if value_61:
                                        def value_62():
                                            nonlocal local_t2p_l52_4223434bf1_21, local_t2p_l53_5fc9cb59f5_36, local_t2p_l54_0591951947_39, local_t2p_l57_b6d032597d_57
                                            with _roots.heap.statement_context:
                                                value_63 = None
                                                try:
                                                    value_65 = local_t2p_l55_88de113ff7_46.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65._read(0)
                                                    _stmt_stack[-1].append(value_66)
                                                    if value_66 is None:
                                                        raise PortableFault(1, None)
                                                    value_67 = value_66.get()
                                                    _stmt_stack[-1].append(value_67)
                                                    value_64 = value_67
                                                except PortableFault as value_68:
                                                    value_63 = value_68
                                                    value_64 = None
                                                value_69 = local_t2p_l53_5fc9cb59f5_36
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = local_t2p_l57_b6d032597d_57
                                                value_72 = _Cell(value_71)
                                                _stmt_stack[-1].append(value_72)
                                                def value_73(capture0):
                                                    def invoke(argument1, argument2):
                                                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68(state, capture0, _Cell(argument1), _Cell(argument2))
                                                    def clone():
                                                        value_74 = capture0.get()
                                                        value_75 = _Cell(value_74)
                                                        return value_73(value_75)
                                                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68), (state, capture0,))
                                                value_76 = _roots.keep(value_73(value_72))
                                                value_77 = _Cell(value_76)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = local_t2p_l46_1d7e83e9bb_0.get()
                                                _stmt_stack[-1].append(value_78)
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = local_t2p_l48_6e13c3f6c3_6.get()
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = _Cell(value_80)
                                                _stmt_stack[-1].append(value_81)
                                                value_82 = local_t2p_l53_5fc9cb59f5_36
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = local_t2p_l54_0591951947_39
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = local_t2p_l57_b6d032597d_57
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                def value_88(capture0, capture1, capture2, capture3, capture4):
                                                    def invoke(argument5, argument6):
                                                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                                    def clone():
                                                        value_89 = capture0.get()
                                                        value_90 = _Cell(value_89)
                                                        value_91 = capture1.get()
                                                        value_92 = _Cell(value_91)
                                                        value_93 = capture2.get()
                                                        value_94 = _Cell(value_93)
                                                        value_95 = capture3.get()
                                                        value_96 = _Cell(value_95)
                                                        value_97 = capture4.get()
                                                        value_98 = _Cell(value_97)
                                                        return value_88(value_90, value_92, value_94, value_96, value_98)
                                                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1), (state, capture0, capture1, capture2, capture3, capture4,))
                                                value_99 = _roots.keep(value_88(value_79, value_81, value_83, value_85, value_87))
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l53_5fc9cb59f5_36
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_102)
                                                _stmt_stack[-1].append(value_103)
                                                if value_103 is None:
                                                    raise PortableFault(1, None)
                                                value_104 = value_103.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = (value_104._fields[2].get() if value_104._addressed & (1 << 2) else value_104._fields[2])
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_70, value_77, value_100, value_106])
                                                _stmt_stack[-1].append(value_107)
                                                if value_63 is not None:
                                                    raise value_63
                                                value_64._cell(5).value = _storage._store_1ace6f09ebc9cd(value_64._cell(5).value, value_107)
                                        value_62()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l54_0591951947_39
                                    if value_108:
                                        def value_110():
                                            nonlocal local_t2p_l52_4223434bf1_21, local_t2p_l53_5fc9cb59f5_36, local_t2p_l54_0591951947_39, local_t2p_l57_b6d032597d_57
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_111 = [_Cell(item) for item in ("data", "isComposing", "inputType", "dataTransfer", "getTargetRanges",)]
                                                    value_112 = _Vector(value_111, 5)
                                                    local_t2p_l58_6c79e4146d_112 = _roots.bind(_Cell(value_112))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_114 = _roots.keep(local_t2p_l58_6c79e4146d_112)
                                                value_115 = value_114
                                            return value_115
                                        value_116 = _roots.keep(value_110())
                                        value_109 = value_116
                                    else:
                                        def value_117():
                                            nonlocal local_t2p_l52_4223434bf1_21, local_t2p_l53_5fc9cb59f5_36, local_t2p_l54_0591951947_39, local_t2p_l57_b6d032597d_57
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_118 = _Cell("data")
                                                    value_119 = _Vector([value_118], 1)
                                                    local_t2p_l59_1390630493_119 = _roots.bind(_Cell(value_119))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_121 = _roots.keep(local_t2p_l59_1390630493_119)
                                                value_122 = value_121
                                            return value_122
                                        value_123 = _roots.keep(value_117())
                                        value_109 = value_123
                                    local_t2p_l60_9f8a8b22eb_123 = _roots.bind(_Cell(value_109))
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
                                        local_t2p_l61_2f58a2b6a6_124 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_126 = local_t2p_l61_2f58a2b6a6_124
                                                value_127 = local_t2p_l60_9f8a8b22eb_123.get()
                                                if value_127 is None:
                                                    raise PortableFault(1, None)
                                                value_128 = value_127.get()
                                                value_129 = len(value_128.cells)
                                                value_130 = int(value_129) & ((1 << 64) - 1)
                                                value_131 = float(value_130)
                                                value_132 = value_126 < value_131
                                                value_133 = value_132
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_133:
                                                break
                                            try:
                                                def value_134():
                                                    nonlocal local_t2p_l52_4223434bf1_21, local_t2p_l53_5fc9cb59f5_36, local_t2p_l54_0591951947_39, local_t2p_l57_b6d032597d_57, local_t2p_l61_2f58a2b6a6_124
                                                    try:
                                                        value_135 = local_t2p_l60_9f8a8b22eb_123.get()
                                                        if value_135 is None:
                                                            raise PortableFault(1, None)
                                                        value_136 = value_135.get()
                                                        value_137 = local_t2p_l61_2f58a2b6a6_124
                                                        value_138 = value_137
                                                        if math.isnan(value_138):
                                                            value_138 = 0
                                                        elif math.isinf(value_138):
                                                            value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                                        else:
                                                            value_138 = int(value_138)
                                                        value_139 = int(value_138) & ((1 << 64) - 1)
                                                        if value_139 < 0 or value_139 >= len(value_136.cells):
                                                            raise PortableFault(1, None)
                                                        value_140 = value_136.cells[value_139].get()
                                                        local_t2p_l62_b3013a9588_140 = value_140
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_142 = local_t2p_l56_3eec12e389_53.get()
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = local_t2p_l53_5fc9cb59f5_36
                                                        value_145 = value_144 + ".prototype"
                                                        value_146 = _Cell(value_145)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = local_t2p_l62_b3013a9588_140
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = local_t2p_l62_b3013a9588_140
                                                        value_150 = value_149 == "getTargetRanges"
                                                        if value_150:
                                                            value_151 = "value"
                                                        else:
                                                            value_151 = "get"
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = local_t2p_l49_dfa465f779_13.get()
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = local_t2p_l53_5fc9cb59f5_36
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l62_b3013a9588_140
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        def value_159(capture0, capture1, capture2):
                                                            def invoke(argument3, argument4):
                                                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_160 = capture0.get()
                                                                value_161 = value_160.clone() if value_160 is not None else None
                                                                value_162 = _Cell(value_161)
                                                                value_163 = capture1.get()
                                                                value_164 = _Cell(value_163)
                                                                value_165 = capture2.get()
                                                                value_166 = _Cell(value_165)
                                                                return value_159(value_162, value_164, value_166)
                                                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111), (state, capture0, capture1, capture2,))
                                                        value_167 = _roots.keep(value_159(value_154, value_156, value_158))
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_143, value_146, value_148, value_152, value_168)
                                                        _stmt_stack[-1].append(value_169)
                                                value_134()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_170():
                                                    nonlocal local_t2p_l52_4223434bf1_21, local_t2p_l53_5fc9cb59f5_36, local_t2p_l54_0591951947_39, local_t2p_l57_b6d032597d_57, local_t2p_l61_2f58a2b6a6_124
                                                    try:
                                                        value_171 = local_t2p_l61_2f58a2b6a6_124
                                                        value_172 = value_171 + 1.0
                                                        local_t2p_l61_2f58a2b6a6_124 = value_172
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_170()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_173 = local_t2p_l52_4223434bf1_21
                                value_174 = value_173 + 1.0
                                local_t2p_l52_4223434bf1_21 = value_174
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
                value_175 = local_t2p_l49_dfa465f779_13.get()
                _roots.operands[0].append(value_175)
                return value_175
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

_linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e = False
def fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e(state, local_t2p_l63_db453540ac_0) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e"
    global _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_jsBrowserLinkedV_3ee6e9232e = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l63_db453540ac_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                local_t2p_l64_adcd6ff785_6 = value_6
                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l64_adcd6ff785_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Document")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l65_f9c133897b_12 = value_12
                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_12)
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
                value_14 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l63_db453540ac_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        def value_21():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_918ee28a17(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_21()
                            return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_918ee28a17, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_918ee28a17), (state, ))
                        value_22 = _roots.keep(value_21())
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_8d05a8979a(state, value_19, value_20, value_23)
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
                value_25 = local_t2p_l65_f9c133897b_12
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("visibilityState")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("get")
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l64_adcd6ff785_6
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        return value_34(value_36, value_38)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436), (state, capture0, capture1,))
                value_39 = _roots.keep(value_34(value_31, value_33))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_26, value_27, value_28, value_29, value_40)
                _stmt_stack[-1].append(value_41)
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
                value_42 = local_t2p_l65_f9c133897b_12
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("Document.prototype")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("hidden")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("get")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l64_adcd6ff785_6
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        return value_51(value_53, value_55)
                    return _Function(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198, invoke, clone, state._function_code(fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198), (state, capture0, capture1,))
                value_56 = _roots.keep(value_51(value_48, value_50))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_43, value_44, value_45, value_46, value_57)
                _stmt_stack[-1].append(value_58)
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_46_ab7b9c40f6 = True
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: element focus requires native focusability and window ownership")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
                _stmt_stack[-1].append(value_6)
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
                return False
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_49_aecaf89182 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l71_410ee583b3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l72_8a8b358134_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_6, value_8, value_9)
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
                value_11 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_focus_ts_active_1647____968b211c09(state, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_51_0190c8edfb = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l76_7abea40ec6_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_6, value_8, value_9)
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
                value_11 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: document.hasFocus requires native window activation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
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
                value_17 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l74_dfd2936577_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                    value_20 = value_23
                value_24 = _Cell(value_20)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_24)
                _stmt_stack[-1].append(value_25)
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, local_t2p_l82_620cd159b2_4, local_t2p_l83_8862fa430a_5):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358, unit_232313f05355, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_56_9df8cf9358 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, local_t2p_l82_620cd159b2_4, local_t2p_l83_8862fa430a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l79_e582939d8a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l82_620cd159b2_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Element")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_8, value_10, value_11)
                local_t2p_l84_b80febd6a6_12 = value_12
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
                value_14 = local_t2p_l79_e582939d8a_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l84_b80febd6a6_12
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                local_t2p_l85_d19e62c43f_22 = value_22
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
                value_24 = local_t2p_l85_d19e62c43f_22
                value_25 = local_t2p_l80_57d75c6e32_2.get()
                value_26 = value_25 == "HTMLElement"
                if value_26:
                    value_27 = "http://www.w3.org/1999/xhtml"
                else:
                    value_27 = "http://www.w3.org/2000/svg"
                value_28 = value_24 != value_27
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l81_ac80d6242e_3.get()
                value_32 = value_31 == "blur"
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l84_b80febd6a6_12
                        value_34 = local_t2p_l78_74f2c69a00_0.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                        value_37 = value_33 == value_36
                        value_38 = value_37
                        if value_37:
                            value_39 = local_t2p_l78_74f2c69a00_0.get()
                            _stmt_stack[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l84_b80febd6a6_12
                            value_43 = -(1.0)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_44 = value_41.invoke(value_42, True, False, value_43)
                            value_38 = value_44
                        if value_38:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l78_74f2c69a00_0.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = -(1.0)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf(state, value_46, value_48)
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
                        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_50)
                        _roots.operands[0].append(value_50)
                        return value_50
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
                local_t2p_l86_e42fdd540d_50 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_52 = -(1.0)
                local_t2p_l87_b8501ed3b0_52 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l83_8862fa430a_5.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = len(value_55.cells)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = float(value_57)
                value_59 = value_58 != 0.0
                value_60 = value_59
                if value_59:
                    value_61 = local_t2p_l83_8862fa430a_5.get()
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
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
                    value_65 = value_62.cells[value_64].get()
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65.tag
                    value_67 = value_66 != 1
                    value_60 = value_67
                value_68 = value_60
                if value_60:
                    value_69 = local_t2p_l83_8862fa430a_5.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    _stmt_stack[-1].append(value_70)
                    value_71 = 0.0
                    if math.isnan(value_71):
                        value_71 = 0
                    elif math.isinf(value_71):
                        value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                    else:
                        value_71 = int(value_71)
                    value_72 = int(value_71) & ((1 << 64) - 1)
                    if value_72 < 0 or value_72 >= len(value_70.cells):
                        raise PortableFault(1, None)
                    value_73 = value_70.cells[value_72].get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73.tag
                    value_75 = value_74 != 0
                    value_68 = value_75
                if value_68:
                    with _roots.heap.scope_context:
                        try:
                            value_76 = local_t2p_l83_8862fa430a_5.get()
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            value_78 = 0.0
                            if math.isnan(value_78):
                                value_78 = 0
                            elif math.isinf(value_78):
                                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                            else:
                                value_78 = int(value_78)
                            value_79 = int(value_78) & ((1 << 64) - 1)
                            if value_79 < 0 or value_79 >= len(value_77.cells):
                                raise PortableFault(1, None)
                            value_80 = value_77.cells[value_79].get()
                            local_t2p_l88_53a4f681e3_80 = value_80
                            _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_80)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_82 = local_t2p_l88_53a4f681e3_80
                            value_83 = value_82.tag
                            value_84 = value_83 != 7
                            if value_84:
                                _stmt_stack.append([])
                                try:
                                    value_85 = _Cell("t2p: primitive FocusOptions requires its original dictionary diagnostic")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    _roots.operands[0].append(value_86)
                                    return value_86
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
                            value_87 = local_t2p_l88_53a4f681e3_80
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("focusVisible")
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                            _stmt_stack[-1].append(value_90)
                            local_t2p_l89_8ab40717a2_90 = value_90
                            _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_90)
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
                            value_92 = local_t2p_l89_8ab40717a2_90
                            value_93 = value_92.tag
                            value_94 = value_93 != 0
                            if value_94:
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l89_8ab40717a2_90
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_96)
                                    if value_97:
                                        value_98 = 1.0
                                    else:
                                        value_98 = 0.0
                                    local_t2p_l87_b8501ed3b0_52 = value_98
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
                            value_99 = local_t2p_l88_53a4f681e3_80
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell("preventScroll")
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                            local_t2p_l86_e42fdd540d_50 = value_104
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
                value_105 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_105)
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = (value_106._fields[7].get() if value_106._addressed & (1 << 7) else value_106._fields[7])
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l84_b80febd6a6_12
                value_109 = local_t2p_l86_e42fdd540d_50
                value_110 = local_t2p_l87_b8501ed3b0_52
                if value_107 is None:
                    raise PortableFault(1, None)
                value_111 = value_107.invoke(value_108, False, value_109, value_110)
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l78_74f2c69a00_0.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l84_b80febd6a6_12
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf(state, value_113, value_115)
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
                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_117)
                _roots.operands[0].append(value_117)
                return value_117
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_d92351aab6(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_67_d92351aab6"
    with state._heap.frame(state, (local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l91_73f9084c56_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_69_9c775a62a1(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_69_9c775a62a1"
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, local_t2p_l95_83189293b8_2, local_t2p_l96_15cb31a92e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l94_457d2acd90_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l95_83189293b8_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l97_710aa6b62f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_7)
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
                value_9 = local_t2p_l97_710aa6b62f_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 == 0.0
                if value_14:
                    value_16 = local_t2p_l93_bae8f70828_0.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l95_83189293b8_2.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a(state, value_17, value_19)
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                    _stmt_stack[-1].append(value_22)
                    value_15 = value_22
                else:
                    value_23 = local_t2p_l97_710aa6b62f_7
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = 0.0
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_24.cells):
                        raise PortableFault(1, None)
                    value_27 = value_24.cells[value_26].get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                    _stmt_stack[-1].append(value_29)
                    value_15 = value_29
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_72_cddf8f0b28 = True
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l99_92f082e013_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l100_b145b592de_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l102_cfdbf1cea5_7 = value_7
                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_7)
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
                value_9 = local_t2p_l102_cfdbf1cea5_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 != 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l102_cfdbf1cea5_7
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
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
                        value_19 = value_16.cells[value_18].get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l100_b145b592de_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_focus_ts_data_2001____0387eb1c6a(state, value_25, value_27)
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
            _stmt_stack.append([])
            try:
                value_29 = _Cell(0.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_74_a77eb0bb8f = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l105_94afa48e74_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l106_ce297db04e_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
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
                value_8 = local_t2p_l103_c6600a5705_0.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                local_t2p_l107_4e12ac27c8_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_12 = local_t2p_l107_4e12ac27c8_10
                        value_13 = value_12 >= 0.0
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l107_4e12ac27c8_10
                            value_16 = local_t2p_l106_ce297db04e_3.get()
                            value_17 = value_15 == value_16
                            if value_17:
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l103_c6600a5705_0.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = -(1.0)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf(state, value_19, value_21)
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
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l104_7e36effbcb_1.get()
                            _stmt_stack[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l107_4e12ac27c8_10
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_26, value_28)
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                            local_t2p_l107_4e12ac27c8_10 = value_31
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
                        pass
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, local_t2p_l112_d2555c70f0_4) -> None:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_76_37f2b1b3c6 = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3, local_t2p_l112_d2555c70f0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l110_ea352cdc7a_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l111_90fcc95819_3.get()
                value_8 = local_t2p_l112_d2555c70f0_4.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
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
                value_10 = local_t2p_l111_90fcc95819_3.get()
                value_11 = local_t2p_l108_d9cd7b3475_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_10 == value_13
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l112_d2555c70f0_4.get()
                    value_17 = value_16 == "disabled"
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l109_9cb708f1bd_1.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l111_90fcc95819_3.get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l112_d2555c70f0_4.get()
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_22, value_24, value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = value_27.tag
                    value_29 = value_28 != 1
                    value_18 = value_29
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l108_d9cd7b3475_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = -(1.0)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_8184c32edf(state, value_31, value_33)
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_93_b25840ae9e(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_93_b25840ae9e"
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l115_7d3eede67d_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l115_7d3eede67d_3)
                    value_6 = value_5
                local_t2p_l116_1b5eaeac14_6 = value_6
                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_6)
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
                value_8 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l113_2af19f2002_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l114_c1b047f1d0_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l116_1b5eaeac14_6
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                    if value_16 is None:
                        value_17 = value_15
                    else:
                        value_17 = value_16[1]
                    value_18 = _roots.keep(value_17)
                    value_11 = value_18
                else:
                    value_19 = local_t2p_l116_1b5eaeac14_6
                    value_11 = value_19
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_98_f00ef35b68 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, local_t2p_l119_ee62bc8e3f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l117_eddef7ff3e_0.get()
                value_5 = value_4 + "Please use the 'new' operator, this DOM object constructor cannot be called as a function."
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, local_t2p_l125_dfc203f750_5, local_t2p_l126_a538c967b7_6):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1, unit_232313f05355, unit_51fda80c043a, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_99_f652fc7ac1 = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, local_t2p_l125_dfc203f750_5, local_t2p_l126_a538c967b7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l126_a538c967b7_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l124_90f030d837_4.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_9, value_10, value_12)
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
                value_14 = local_t2p_l126_a538c967b7_6.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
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
                value_18 = value_15.cells[value_17].get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l124_90f030d837_4.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_19, value_21)
                local_t2p_l127_ca7e0756c7_22 = value_22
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
                value_24 = local_t2p_l126_a538c967b7_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l128_3a025aedb1_27 = value_27
                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_27)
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
                value_29 = local_t2p_l128_3a025aedb1_27
                value_30 = value_29.tag
                value_31 = value_30 != 7
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l128_3a025aedb1_27
                    value_34 = value_33.tag
                    value_35 = value_34 != 0
                    value_32 = value_35
                value_36 = value_32
                if value_32:
                    value_37 = local_t2p_l128_3a025aedb1_27
                    value_38 = value_37.tag
                    value_39 = value_38 != 1
                    value_36 = value_39
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l124_90f030d837_4.get()
                        value_41 = value_40 + "Expected a dictionary"
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        _roots.operands[0].append(value_43)
                        return value_43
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
                value_44 = local_t2p_l128_3a025aedb1_27
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("bubbles")
                _stmt_stack[-1].append(value_46)
                value_47 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                local_t2p_l129_56603719a4_49 = value_49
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
                value_51 = local_t2p_l128_3a025aedb1_27
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("cancelable")
                _stmt_stack[-1].append(value_53)
                value_54 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                local_t2p_l130_57da4bd172_56 = value_56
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
                value_58 = local_t2p_l128_3a025aedb1_27
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("composed")
                _stmt_stack[-1].append(value_60)
                value_61 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                local_t2p_l131_8161343142_63 = value_63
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
                value_65 = local_t2p_l128_3a025aedb1_27
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("detail")
                _stmt_stack[-1].append(value_67)
                value_68 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc(state, value_69)
                local_t2p_l132_5f21fb8a24_70 = value_70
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
                value_72 = local_t2p_l128_3a025aedb1_27
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("view")
                _stmt_stack[-1].append(value_74)
                value_75 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l133_93c8fd8dd5_75 = value_75
                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_75)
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
                value_77 = local_t2p_l133_93c8fd8dd5_75
                value_78 = value_77.tag
                value_79 = value_78 != 0
                value_80 = value_79
                if value_79:
                    value_81 = local_t2p_l133_93c8fd8dd5_75
                    value_82 = value_81.tag
                    value_83 = value_82 != 1
                    value_80 = value_83
                value_84 = value_80
                if value_80:
                    value_85 = local_t2p_l133_93c8fd8dd5_75
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l120_83e9545801_0.get()
                    _stmt_stack[-1].append(value_87)
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    _stmt_stack[-1].append(value_88)
                    value_89 = (value_88._fields[2].get() if value_88._addressed & (1 << 2) else value_88._fields[2])
                    _stmt_stack[-1].append(value_89)
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_86, value_90)
                    value_92 = not (value_91)
                    value_84 = value_92
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l124_90f030d837_4.get()
                        value_94 = value_93 + "Expected a Window"
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_95)
                        _stmt_stack[-1].append(value_96)
                        _roots.operands[0].append(value_96)
                        return value_96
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
                value_97 = local_t2p_l128_3a025aedb1_27
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("data")
                _stmt_stack[-1].append(value_99)
                value_100 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_98, value_99)
                _stmt_stack[-1].append(value_100)
                local_t2p_l134_a802cd0be7_100 = value_100
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_100)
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
                value_102 = local_t2p_l123_b768544202_3.get()
                value_103 = value_102
                if value_102:
                    value_104 = local_t2p_l134_a802cd0be7_100
                    value_105 = value_104.tag
                    value_106 = value_105 == 0
                    value_107 = value_106
                    if not value_106:
                        value_108 = local_t2p_l134_a802cd0be7_100
                        value_109 = value_108.tag
                        value_110 = value_109 == 1
                        value_107 = value_110
                    value_103 = value_107
                if value_103:
                    value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                    _stmt_stack[-1].append(value_112)
                    value_111 = value_112
                else:
                    value_113 = local_t2p_l134_a802cd0be7_100
                    value_114 = value_113.tag
                    value_115 = value_114 == 0
                    if value_115:
                        value_116 = ""
                    else:
                        value_117 = local_t2p_l134_a802cd0be7_100
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l124_90f030d837_4.get()
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_118, value_120)
                        value_116 = value_121
                    value_122 = _Cell(value_116)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_122)
                    _stmt_stack[-1].append(value_123)
                    value_111 = value_123
                local_t2p_l135_096085a258_123 = value_111
                _roots.scopes[-1].append(local_t2p_l135_096085a258_123)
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
                value_125 = local_t2p_l123_b768544202_3.get()
                if value_125:
                    value_127 = local_t2p_l128_3a025aedb1_27
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = _Cell("dataTransfer")
                    _stmt_stack[-1].append(value_129)
                    value_130 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_128, value_129)
                    _stmt_stack[-1].append(value_130)
                    value_126 = value_130
                else:
                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_131)
                    value_126 = value_131
                local_t2p_l136_ae846fa7aa_131 = value_126
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_131)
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
                value_133 = local_t2p_l136_ae846fa7aa_131
                value_134 = value_133.tag
                value_135 = value_134 != 1
                value_136 = value_135
                if value_135:
                    value_137 = local_t2p_l136_ae846fa7aa_131
                    value_138 = value_137.tag
                    value_139 = value_138 != 0
                    value_136 = value_139
                if value_136:
                    _stmt_stack.append([])
                    try:
                        value_140 = _Cell("t2p: synthetic input data transfer requires a DataTransfer owner")
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_140)
                        _stmt_stack[-1].append(value_141)
                        _roots.operands[0].append(value_141)
                        return value_141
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
                value_142 = local_t2p_l123_b768544202_3.get()
                if value_142:
                    value_144 = local_t2p_l128_3a025aedb1_27
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell("inputType")
                    _stmt_stack[-1].append(value_146)
                    value_147 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_145, value_146)
                    _stmt_stack[-1].append(value_147)
                    value_143 = value_147
                else:
                    value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_148)
                    value_143 = value_148
                local_t2p_l137_81d478ef98_148 = value_143
                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_148)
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
                value_150 = local_t2p_l137_81d478ef98_148
                value_151 = value_150.tag
                value_152 = value_151 == 0
                if value_152:
                    value_153 = ""
                else:
                    value_154 = local_t2p_l137_81d478ef98_148
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = local_t2p_l124_90f030d837_4.get()
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_155, value_157)
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = fn_t2p_rt_browser_focus_ts_inputOperation_8_d6054001dc(state, value_159)
                    value_153 = value_160
                local_t2p_l138_ca7e7b6362_160 = value_153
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
                value_162 = local_t2p_l123_b768544202_3.get()
                value_163 = value_162
                if value_162:
                    value_164 = local_t2p_l128_3a025aedb1_27
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = _Cell("isComposing")
                    _stmt_stack[-1].append(value_166)
                    value_167 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_165, value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = _Cell(value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_168)
                    value_163 = value_169
                local_t2p_l139_5521bc3a57_169 = value_163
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
                value_171 = local_t2p_l123_b768544202_3.get()
                if value_171:
                    value_173 = local_t2p_l128_3a025aedb1_27
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = _Cell("targetRanges")
                    _stmt_stack[-1].append(value_175)
                    value_176 = fn_t2p_rt_browser_focus_ts_initField_8154___2f3be4ad4a(state, value_174, value_175)
                    _stmt_stack[-1].append(value_176)
                    value_172 = value_176
                else:
                    value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_177)
                    value_172 = value_177
                local_t2p_l140_e536a2cffc_177 = value_172
                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_177)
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
                value_179 = local_t2p_l140_e536a2cffc_177
                value_180 = value_179.tag
                value_181 = value_180 != 0
                value_182 = value_181
                if value_181:
                    value_183 = local_t2p_l140_e536a2cffc_177
                    value_184 = _Cell(value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_184)
                    value_186 = not (value_185)
                    value_187 = value_186
                    if not value_186:
                        value_188 = local_t2p_l140_e536a2cffc_177
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_189)
                        value_191 = value_190 != 0.0
                        value_187 = value_191
                    value_182 = value_187
                if value_182:
                    _stmt_stack.append([])
                    try:
                        value_192 = _Cell("t2p: input target ranges need StaticRange storage")
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_192)
                        _stmt_stack[-1].append(value_193)
                        _roots.operands[0].append(value_193)
                        return value_193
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
                value_194 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = local_t2p_l122_6062ad4e09_2.get()
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = local_t2p_l127_ca7e0756c7_22
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = local_t2p_l129_56603719a4_49
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l130_57da4bd172_56
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = local_t2p_l131_8161343142_63
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(False)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_195, value_197, value_199, value_201, value_203, value_205, value_206)
                _stmt_stack[-1].append(value_207)
                local_t2p_l141_870182163f_207 = value_207
                _roots.scopes[-1].append(local_t2p_l141_870182163f_207)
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_209 = local_t2p_l122_6062ad4e09_2.get()
                                value_210 = local_t2p_l135_096085a258_123
                                value_211 = local_t2p_l139_5521bc3a57_169
                                value_212 = local_t2p_l138_ca7e7b6362_160
                                value_213 = local_t2p_l133_93c8fd8dd5_75
                                value_214 = value_213.tag
                                value_215 = value_214 == 0
                                if value_215:
                                    value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                    _stmt_stack[-1].append(value_217)
                                    value_216 = value_217
                                else:
                                    value_218 = local_t2p_l133_93c8fd8dd5_75
                                    value_216 = value_218
                                value_219 = local_t2p_l132_5f21fb8a24_70
                                value_220 = _roots.keep(Type_t2p_rt_browser_focus_ts_EditorDetails_80_196411d38a(value_209, value_210, value_211, value_212, value_216, value_219))
                                local_t2p_l142_7614050236_220 = _roots.bind(_Cell(value_220))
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
                            value_222 = _roots.keep(local_t2p_l142_7614050236_220)
                            value_223 = value_222
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _roots.keep(_Vector([value_224], 1))
                        local_t2p_l143_6d81c35155_225 = _roots.bind(_Cell(value_225))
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
                    value_227 = _roots.keep(local_t2p_l143_6d81c35155_225)
                    value_228 = value_227
                local_t2p_l144_afba9a0f90_228 = value_228
                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_228)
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
                value_230 = local_t2p_l141_870182163f_207
                if value_230 is None:
                    raise PortableFault(1, None)
                value_231 = value_230.get()
                _stmt_stack[-1].append(value_231)
                value_232 = (value_231._fields[3].get() if value_231._addressed & (1 << 3) else value_231._fields[3])
                _stmt_stack[-1].append(value_232)
                value_233 = value_232.tag
                value_234 = value_233 == 7
                value_235 = value_234
                if value_234:
                    value_236 = local_t2p_l125_dfc203f750_5.get()
                    _stmt_stack[-1].append(value_236)
                    value_237 = value_236.tag
                    value_238 = value_237 == 7
                    value_235 = value_238
                if value_235:
                    try:
                        value_239 = None
                        try:
                            value_241 = local_t2p_l141_870182163f_207
                            if value_241 is None:
                                raise PortableFault(1, None)
                            value_242 = value_241.get()
                            value_243 = (value_242._fields[3].get() if value_242._addressed & (1 << 3) else value_242._fields[3])
                            if value_243.tag != 7:
                                raise PortableFault(1, None)
                            value_244 = value_243._read(0)
                            if value_244 is None:
                                raise PortableFault(1, None)
                            value_245 = value_244.get()
                            value_240 = value_245
                        except PortableFault as value_246:
                            value_239 = value_246
                            value_240 = None
                        value_247 = local_t2p_l125_dfc203f750_5.get()
                        if value_247.tag != 7:
                            raise PortableFault(1, None)
                        value_248 = value_247._read(0)
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248.get()
                        value_250 = (value_249._fields[0].get() if value_249._addressed & (1 << 0) else value_249._fields[0])
                        if value_239 is not None:
                            raise value_239
                        value_240._cell(0).value = value_250
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_251 = local_t2p_l121_e79894b9e9_1.get()
                        _stmt_stack[-1].append(value_251)
                        value_252 = local_t2p_l141_870182163f_207
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        _stmt_stack[-1].append(value_253)
                        value_254 = (value_253._fields[3].get() if value_253._addressed & (1 << 3) else value_253._fields[3])
                        _stmt_stack[-1].append(value_254)
                        if value_254.tag != 7:
                            raise PortableFault(1, None)
                        value_255 = value_254._read(0)
                        _stmt_stack[-1].append(value_255)
                        value_256 = local_t2p_l144_afba9a0f90_228
                        if not isinstance(value_251, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_251.check(state._heap, value_255, 1, "t2p: invalid weak-table handle")
                        value_251.set_entry(value_255, value_256)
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
                value_257 = local_t2p_l141_870182163f_207
                if value_257 is None:
                    raise PortableFault(1, None)
                value_258 = value_257.get()
                value_259 = (value_258._fields[3].get() if value_258._addressed & (1 << 3) else value_258._fields[3])
                _roots.operands[0].append(value_259)
                return value_259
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_2961399111 = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, local_t2p_l148_6d4368a803_3, local_t2p_l149_a3697c3e83_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l148_6d4368a803_3.get()
                _stmt_stack[-1].append(value_7)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_8 = value_6.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l150_e87f8ce08f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_8)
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
                value_10 = local_t2p_l150_e87f8ce08f_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l150_e87f8ce08f_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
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
                    value_21 = value_18.cells[value_20].get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    value_24 = local_t2p_l146_e0c98ecf34_1.get()
                    value_25 = value_23 != value_24
                    value_16 = value_25
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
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
                value_28 = local_t2p_l147_f90dc91665_2.get()
                value_29 = value_28 == "data"
                if value_29:
                    try:
                        value_30 = local_t2p_l150_e87f8ce08f_8
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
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
                        value_34 = value_31.cells[value_33].get()
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                        _roots.operands[0].append(value_36)
                        return value_36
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
                value_37 = local_t2p_l147_f90dc91665_2.get()
                value_38 = value_37 == "inputType"
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l150_e87f8ce08f_8
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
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
                        value_43 = value_40.cells[value_42].get()
                        _stmt_stack[-1].append(value_43)
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[3].get() if value_44._addressed & (1 << 3) else value_44._fields[3])
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        _roots.operands[0].append(value_47)
                        return value_47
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
                value_48 = local_t2p_l147_f90dc91665_2.get()
                value_49 = value_48 == "isComposing"
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l150_e87f8ce08f_8
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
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
                        value_54 = value_51.cells[value_53].get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        _roots.operands[0].append(value_58)
                        return value_58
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
                value_59 = local_t2p_l147_f90dc91665_2.get()
                value_60 = value_59 == "getTargetRanges"
                if value_60:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_61 = _Vector([], 0)
                                local_t2p_l151_9fc4f6207a_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l151_9fc4f6207a_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        _roots.operands[0].append(value_66)
                        return value_66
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
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_67)
                _roots.operands[0].append(value_67)
                return value_67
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

def fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_918ee28a17(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3) -> bool:
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_12_918ee28a17"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3, _leaf_result))

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436(state, local_t2p_l156_cfe87aebb9_0, local_t2p_l157_50fb04dc1b_1, local_t2p_l158_d72a5b5a82_2, local_t2p_l159_6525af1b89_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436, unit_51fda80c043a, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_af03737436 = True
    with state._heap.frame(state, (local_t2p_l156_cfe87aebb9_0, local_t2p_l157_50fb04dc1b_1, local_t2p_l158_d72a5b5a82_2, local_t2p_l159_6525af1b89_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l157_50fb04dc1b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l158_d72a5b5a82_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_6, value_8, value_9)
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
                value_11 = local_t2p_l156_cfe87aebb9_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                if value_13:
                    value_14 = "visible"
                else:
                    value_14 = "hidden"
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198 = False
def fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3):
    "Generated function: fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198"
    global _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198, unit_557cc4ea44b0, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_focus_ts_t2p_static_fn_13_47523cd198 = True
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1, local_t2p_l162_8080691cd2_2, local_t2p_l163_2b47db7f96_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l161_56399994a4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l162_8080691cd2_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_6, value_8, value_9)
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
                value_11 = local_t2p_l160_dba3228c45_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = not (value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

def fn_t2p_rt_browser_focus_ts_missing_1174___i_8b4bceab95(state):
    "Generated function: fn_t2p_rt_browser_focus_ts_missing_1174___i_8b4bceab95"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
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
