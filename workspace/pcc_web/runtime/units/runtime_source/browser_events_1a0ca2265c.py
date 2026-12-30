# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a, unit_232313f05355, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3_4724bf89c3_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3_4724bf89c3_2
                            value_5 = local_t2p_l1_135d58562b_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l1_135d58562b_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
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
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l2_2f5406a576_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_24, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l1_135d58562b_0.get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = local_t2p_l3_4724bf89c3_2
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
                                        value_35 = value_31.cells[value_34].get()
                                        _roots.operands[0].append(value_35)
                                        return value_35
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
                                value_36 = local_t2p_l3_4724bf89c3_2
                                value_37 = value_36 + 1.0
                                local_t2p_l3_4724bf89c3_2 = value_37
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
                value_38 = local_t2p_l2_2f5406a576_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = value_38.tag
                value_40 = value_39 == 7
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l2_2f5406a576_1.get()
                    _stmt_stack[-1].append(value_42)
                    if value_42.tag != 7:
                        raise PortableFault(1, None)
                    value_43 = value_42._read(0)
                    _stmt_stack[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                    _stmt_stack[-1].append(value_45)
                    value_46 = _storage._read_tag_1ace6f09ebc9cd(value_45, _roots.operands[-1])
                    value_47 = value_46 == 37
                    value_41 = value_47
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1_135d58562b_0.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l2_2f5406a576_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("Node")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_51, value_53, value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_56 = local_t2p_l1_135d58562b_0.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2_2f5406a576_1.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_61)
                _stmt_stack[-1].append(value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _stmt_stack[-1].append(value_66)
                value_67 = (value_66._fields[5].get() if value_66._addressed & (1 << 5) else value_66._fields[5])
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_64, value_68)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_4, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6_67104717c4_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    value_13 = local_t2p_l6_67104717c4_9
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l4_683efe3e44_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                if value_11 is not None:
                    raise value_11
                value_12._cell(0).value = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6_67104717c4_9
                value_24 = value_22.capacity
                try:
                    value_22.cells.append(_Cell(value_23))
                    value_25 = len(value_22.cells)
                    value_22.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                    if value_22.capacity != value_24:
                        value_22.owner = object()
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
                value_26 = local_t2p_l6_67104717c4_9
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd, unit_232313f05355, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l7_cf2c831fd4_0.get()
                            _stmt_stack[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l8_73d7c64049_1.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543.get()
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
                            local_t2p_l9_48b1474cb7_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_14)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_16 = local_t2p_l9_48b1474cb7_14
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
                                    value_22 = local_t2p_l9_48b1474cb7_14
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
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_30, value_31, value_32, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, local_t2p_l14_1e0578a88a_4, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2, unit_1b146fe98089, unit_232313f05355, unit_3e8550d7330a, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b33da46ed721, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1, local_t2p_l12_ce5cecb714_2, local_t2p_l13_7c5e0b83ce_3, local_t2p_l14_1e0578a88a_4, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11_3de17e38ad_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_11, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l17_abcbcd630c_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l17_abcbcd630c_21.get()
                _stmt_stack[-1].append(value_23)
                value_24 = value_23.tag
                value_25 = value_24 == 7
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l17_abcbcd630c_21.get()
                            if value_28.tag != 7:
                                raise PortableFault(1, None)
                            value_29 = value_28._read(0)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_27 = value_30
                        except PortableFault as value_31:
                            value_26 = value_31
                            value_27 = None
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(9).value = True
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
                value_32 = local_t2p_l17_abcbcd630c_21.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l12_ce5cecb714_2.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l13_7c5e0b83ce_3.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l14_1e0578a88a_4.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l15_c11a0aeb31_5.get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l16_0ee134e0ea_6.get()
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_33, value_35, value_37, value_39, value_41, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l18_8601e4b9fd_44 = value_44
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l17_abcbcd630c_21.get()
                _stmt_stack[-1].append(value_46)
                value_47 = value_46.tag
                value_48 = value_47 == 7
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l10_bfb1783f2d_0.get()
                        _stmt_stack[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l17_abcbcd630c_21.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52.tag != 7:
                            raise PortableFault(1, None)
                        value_53 = value_52._read(0)
                        _stmt_stack[-1].append(value_53)
                        with _roots.heap.scope_context:
                            try:
                                value_54 = local_t2p_l18_8601e4b9fd_44
                                value_55 = _Cell(value_54)
                                value_56 = _Vector([value_55], 1)
                                local_t2p_l19_4c1a73dcb3_56 = _roots.bind(_Cell(value_56))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_58 = _roots.keep(local_t2p_l19_4c1a73dcb3_56)
                            value_59 = value_58
                        if not isinstance(value_51, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_51.check(state._heap, value_53, 1, "t2p: invalid weak-table handle")
                        value_51.set_entry(value_53, value_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = _Cell("Event.instance")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_3b4846cf47(state, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l20_414de710bd_61 = value_61
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_61)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l17_abcbcd630c_21.get()
                _stmt_stack[-1].append(value_63)
                value_64 = value_63.tag
                value_65 = value_64 == 7
                if value_65:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l21_5df930dc86_65 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_67 = local_t2p_l21_5df930dc86_65
                                    value_68 = local_t2p_l20_414de710bd_61
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    value_70 = len(value_69.cells)
                                    value_71 = int(value_70) & ((1 << 64) - 1)
                                    value_72 = float(value_71)
                                    value_73 = value_67 < value_72
                                    value_74 = value_73
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_74:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_75 = local_t2p_l20_414de710bd_61
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            value_77 = local_t2p_l21_5df930dc86_65
                                            value_78 = value_77
                                            if math.isnan(value_78):
                                                value_78 = 0
                                            elif math.isinf(value_78):
                                                value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                            else:
                                                value_78 = int(value_78)
                                            value_79 = int(value_78) & ((1 << 64) - 1)
                                            if value_79 < 0 or value_79 >= len(value_76.cells):
                                                raise PortableFault(1, None)
                                            value_80 = value_76.cells[value_79].get()
                                            local_t2p_l22_ac72df1520_80 = _roots.bind(_Cell(value_80))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_82 = local_t2p_l22_ac72df1520_80.get()
                                            _stmt_stack[-1].append(value_82)
                                            if value_82 is None:
                                                raise PortableFault(1, None)
                                            value_83 = value_82.get()
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                            value_85 = value_84 == "isTrusted"
                                            if value_85:
                                                def value_86():
                                                    nonlocal local_t2p_l21_5df930dc86_65
                                                    with _roots.heap.statement_context:
                                                        value_87 = local_t2p_l17_abcbcd630c_21.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        if value_87.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87._read(0)
                                                        _stmt_stack[-1].append(value_88)
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                                                        _stmt_stack[-1].append(value_90)
                                                        if value_90 is None:
                                                            raise PortableFault(1, None)
                                                        value_91 = value_90.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_92 = local_t2p_l22_ac72df1520_80.get()
                                                                _stmt_stack[-1].append(value_92)
                                                                if value_92 is None:
                                                                    raise PortableFault(1, None)
                                                                value_93 = value_92.get()
                                                                _stmt_stack[-1].append(value_93)
                                                                value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                                                                value_95 = _Cell(value_94)
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                                _stmt_stack[-1].append(value_97)
                                                                value_98 = local_t2p_l22_ac72df1520_80.get()
                                                                _stmt_stack[-1].append(value_98)
                                                                if value_98 is None:
                                                                    raise PortableFault(1, None)
                                                                value_99 = value_98.get()
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = (value_99._fields[9].get() if value_99._addressed & (1 << 9) else value_99._fields[9])
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _Cell(value_100)
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = local_t2p_l10_bfb1783f2d_0.get()
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = _Cell(value_102)
                                                                _stmt_stack[-1].append(value_103)
                                                                def value_104(capture0):
                                                                    def invoke(argument1, argument2):
                                                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, capture0, _Cell(argument1), _Cell(argument2))
                                                                    def clone():
                                                                        value_105 = capture0.get()
                                                                        value_106 = _Cell(value_105)
                                                                        return value_104(value_106)
                                                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c), (state, capture0,))
                                                                value_107 = _roots.keep(value_104(value_103))
                                                                value_108 = _Cell(value_107)
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, value_101, value_108)
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = local_t2p_l22_ac72df1520_80.get()
                                                                _stmt_stack[-1].append(value_111)
                                                                if value_111 is None:
                                                                    raise PortableFault(1, None)
                                                                value_112 = value_111.get()
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = (value_112._fields[2].get() if value_112._addressed & (1 << 2) else value_112._fields[2])
                                                                value_114 = local_t2p_l22_ac72df1520_80.get()
                                                                _stmt_stack[-1].append(value_114)
                                                                if value_114 is None:
                                                                    raise PortableFault(1, None)
                                                                value_115 = value_114.get()
                                                                _stmt_stack[-1].append(value_115)
                                                                value_116 = (value_115._fields[4].get() if value_115._addressed & (1 << 4) else value_115._fields[4])
                                                                value_117 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_96, value_97, value_109, value_110, True, value_113, False, value_116, ""))
                                                                local_t2p_l23_70c7383ef8_117 = _roots.bind(_Cell(value_117))
                                                            value_119 = _roots.keep(local_t2p_l23_70c7383ef8_117)
                                                            value_120 = value_119
                                                        value_121 = value_91.capacity
                                                        try:
                                                            value_91.cells.append(_Cell(value_120))
                                                            value_122 = len(value_91.cells)
                                                            value_91.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                                            if value_91.capacity != value_121:
                                                                value_91.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_86()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_123 = local_t2p_l21_5df930dc86_65
                                        value_124 = value_123 + 1.0
                                        local_t2p_l21_5df930dc86_65 = value_124
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_125 = local_t2p_l18_8601e4b9fd_44
                _roots.operands[0].append(value_125)
                return value_125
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

_linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = False
def fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e"
    global _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24_80c640f929_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l24_80c640f929_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 != 0
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l24_80c640f929_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l25_e68f9c066f_1.get()
                        value_15 = value_14 + "The provided value is not of type 'EventInit'."
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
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

_linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = False
def fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1):
    "Generated function: fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f"
    global _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l26_3953cfda15_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    value_7 = local_t2p_l26_3953cfda15_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = local_t2p_l27_bbe1d21ecf_1.get()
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

_linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = False
def fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2):
    "Generated function: fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4"
    global _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l31_c45a39a612_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l31_c45a39a612_4)
                    value_7 = value_6
                local_t2p_l32_adacdc6612_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Node")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_12, value_14, value_15)
                local_t2p_l33_2273933e52_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_18 = local_t2p_l33_2273933e52_16
                        value_19 = value_18 >= 0.0
                        value_20 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_20:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l32_adacdc6612_7.get()
                            _stmt_stack[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l28_fa5f01525c_0.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l28_fa5f01525c_0.get()
                            _stmt_stack[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l33_2273933e52_16
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_28, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_24, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = value_22.capacity
                            try:
                                value_22.cells.append(_Cell(value_33))
                                value_35 = len(value_22.cells)
                                value_22.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                                if value_22.capacity != value_34:
                                    value_22.owner = object()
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
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l33_2273933e52_16
                            value_37 = value_36 == 0.0
                            if value_37:
                                with _roots.heap.statement_context:
                                    value_38 = local_t2p_l30_f4b3324412_2.get()
                                    _stmt_stack[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                                    value_41 = value_40 != "load"
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l28_fa5f01525c_0.get()
                                        _stmt_stack[-1].append(value_43)
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                                        _stmt_stack[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = value_47.tag
                                        value_49 = value_48 != 1
                                        value_42 = value_49
                                    if value_42:
                                        def value_50():
                                            nonlocal local_t2p_l33_2273933e52_16
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l32_adacdc6612_7.get()
                                                _stmt_stack[-1].append(value_51)
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = local_t2p_l28_fa5f01525c_0.get()
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = local_t2p_l28_fa5f01525c_0.get()
                                                _stmt_stack[-1].append(value_55)
                                                if value_55 is None:
                                                    raise PortableFault(1, None)
                                                value_56 = value_55.get()
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                                _stmt_stack[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = (value_58._fields[6].get() if value_58._addressed & (1 << 6) else value_58._fields[6])
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _Cell(value_59)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_54, value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = value_52.capacity
                                                try:
                                                    value_52.cells.append(_Cell(value_61))
                                                    value_63 = len(value_52.cells)
                                                    value_52.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                                                    if value_52.capacity != value_62:
                                                        value_52.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_50()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l28_fa5f01525c_0.get()
                            _stmt_stack[-1].append(value_64)
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                            _stmt_stack[-1].append(value_66)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l33_2273933e52_16
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_69, value_71)
                            _stmt_stack[-1].append(value_72)
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = (value_73._fields[5].get() if value_73._addressed & (1 << 5) else value_73._fields[5])
                            local_t2p_l33_2273933e52_16 = value_74
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_75 = local_t2p_l32_adacdc6612_7.get()
                _roots.operands[0].append(value_75)
                return value_75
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

_linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = False
def fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17"
    global _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_4, value_8)
                if value_9:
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
                value_10 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10.tag
                value_12 = value_11 != 7
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l35_b2aa569bbd_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14.tag != 7:
                        raise PortableFault(1, None)
                    value_15 = value_14._read(0)
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._read_tag_1ace6f09ebc9cd(value_17, _roots.operands[-1])
                    value_19 = value_18 != 37
                    value_13 = value_19
                if value_13:
                    try:
                        return False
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
                value_20 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("Node")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_23, value_25, value_26)
                local_t2p_l36_817f2a98e4_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("html")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_34, value_35, value_36)
                local_t2p_l37_91a9f6584d_37 = value_37
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l37_91a9f6584d_37
                value_40 = value_39 < 0.0
                if value_40:
                    value_42 = -(1.0)
                    value_41 = value_42
                else:
                    value_43 = local_t2p_l34_ff37ecc8ca_0.get()
                    _stmt_stack[-1].append(value_43)
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43.get()
                    _stmt_stack[-1].append(value_44)
                    value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l37_91a9f6584d_37
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell("body")
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_48, value_50, value_51)
                    value_41 = value_52
                local_t2p_l38_1ba6fabe56_52 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l36_817f2a98e4_27
                value_55 = value_54 == 0.0
                value_56 = value_55
                if not value_55:
                    value_57 = local_t2p_l36_817f2a98e4_27
                    value_58 = local_t2p_l37_91a9f6584d_37
                    value_59 = value_57 == value_58
                    value_56 = value_59
                value_60 = value_56
                if not value_56:
                    value_61 = local_t2p_l36_817f2a98e4_27
                    value_62 = local_t2p_l38_1ba6fabe56_52
                    value_63 = value_61 == value_62
                    value_60 = value_63
                return value_60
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

def fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d"
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Event")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l41_2e65edf862_2.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_5, value_6, value_8, value_9, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l42_cf6373f4d7_13 = value_13
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l42_cf6373f4d7_13
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_16, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032"
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l44_98e87f3811_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l45_43479e4ff3_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_5, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l46_1d7e83e9bb_10 = value_10
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l45_43479e4ff3_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l46_1d7e83e9bb_10
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, capture0, capture1)
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_19(value_21, value_23)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9), (state, capture0, capture1,))
                value_24 = _roots.keep(value_19(value_16, value_18))
                if value_14 is None:
                    raise PortableFault(1, None)
                value_25 = value_14.invoke(value_24)
                _stmt_stack[-1].append(value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = False
def fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38, unit_557cc4ea44b0, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l49_dfa465f779_2.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                if value_6:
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
                value_7 = local_t2p_l47_e24738c294_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l50_a93244f920_11 = value_11
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l50_a93244f920_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l48_6e13c3f6c3_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__20b0dae1c7(state, value_14, value_16)
                local_t2p_l51_495981ac44_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l51_495981ac44_17
                value_20 = value_19 < 0.0
                if value_20:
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
                value_21 = local_t2p_l50_a93244f920_11
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l51_495981ac44_17
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("novalidate")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_22, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = value_26.tag
                value_28 = value_27 == 1
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l50_a93244f920_11
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l48_6e13c3f6c3_1.get()
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell("formnovalidate")
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_31, value_33, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35.tag
                    value_37 = value_36 == 1
                    value_29 = value_37
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_38 = _Cell("t2p: form submission requires interactive constraint validation")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_38)
                        _stmt_stack[-1].append(value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("SubmitEvent")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("submit")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_41, value_42, value_43, value_44, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l52_4223434bf1_48 = value_48
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = None
                try:
                    value_52 = local_t2p_l52_4223434bf1_48
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    value_51 = value_53
                except PortableFault as value_54:
                    value_50 = value_54
                    value_51 = None
                if value_50 is not None:
                    raise value_50
                value_51._cell(0).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = None
                try:
                    value_57 = local_t2p_l52_4223434bf1_48
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l48_6e13c3f6c3_1.get()
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_63, value_65)
                _stmt_stack[-1].append(value_66)
                if value_55 is not None:
                    raise value_55
                value_56._cell(1).value = value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l51_495981ac44_17
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_72, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l52_4223434bf1_48
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_68, value_76, value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l52_4223434bf1_48
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[14].get() if value_81._addressed & (1 << 14) else value_81._fields[14])
                value_83 = not (value_82)
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_84 = _Cell("t2p: uncancelled form submission requires document navigation")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_84)
                        _stmt_stack[-1].append(value_85)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac = False
def fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac, unit_232313f05355, unit_557cc4ea44b0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b33da46ed721, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l54_0591951947_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 == 0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l54_0591951947_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = value_9.tag
                    value_11 = value_10 == 1
                    value_8 = value_11
                if value_8:
                    value_13 = local_t2p_l53_5fc9cb59f5_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    _stmt_stack[-1].append(value_15)
                    value_12 = value_15
                else:
                    value_16 = local_t2p_l54_0591951947_1.get()
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                local_t2p_l57_b6d032597d_16 = value_12
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l57_b6d032597d_16
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l58_6c79e4146d_22 = value_22
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l56_3eec12e389_3.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_24, value_26)
                local_t2p_l59_1390630493_27 = value_27
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l55_88de113ff7_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l56_3eec12e389_3.get()
                value_32 = value_31 == "dispatchEvent"
                if value_32:
                    value_33 = 1.0
                else:
                    value_33 = 2.0
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l59_1390630493_27
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_30, value_34, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l56_3eec12e389_3.get()
                value_39 = value_38 == "dispatchEvent"
                if value_39:
                    with _roots.heap.scope_context:
                        try:
                            value_40 = local_t2p_l55_88de113ff7_2.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = 0.0
                            if math.isnan(value_42):
                                value_42 = 0
                            elif math.isinf(value_42):
                                value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                            else:
                                value_42 = int(value_42)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            if value_43 < 0 or value_43 >= len(value_41.cells):
                                raise PortableFault(1, None)
                            value_44 = value_41.cells[value_43].get()
                            local_t2p_l60_9f8a8b22eb_44 = value_44
                            _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_44)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l60_9f8a8b22eb_44
                            value_47 = value_46.tag
                            value_48 = value_47 == 7
                            value_49 = value_48
                            if value_48:
                                value_50 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = (value_51._fields[4].get() if value_51._addressed & (1 << 4) else value_51._fields[4])
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l60_9f8a8b22eb_44
                                if value_53.tag != 7:
                                    raise PortableFault(1, None)
                                value_54 = value_53._read(0)
                                _stmt_stack[-1].append(value_54)
                                if not isinstance(value_52, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_52.check(state._heap, value_54, 1, "t2p: invalid weak-table handle")
                                value_55 = id(value_54) in value_52.entries
                                value_49 = value_55
                            local_t2p_l61_2f58a2b6a6_55 = value_49
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_57 = local_t2p_l61_2f58a2b6a6_55
                            value_58 = not (value_57)
                            if value_58:
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l59_1390630493_27
                                    value_60 = value_59 + "parameter 1 is not of type 'Event'."
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    raise _Return(value_62)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_63 = local_t2p_l53_5fc9cb59f5_0.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l55_88de113ff7_2.get()
                            _stmt_stack[-1].append(value_65)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = 0.0
                            if math.isnan(value_67):
                                value_67 = 0
                            elif math.isinf(value_67):
                                value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                            else:
                                value_67 = int(value_67)
                            value_68 = int(value_67) & ((1 << 64) - 1)
                            if value_68 < 0 or value_68 >= len(value_66.cells):
                                raise PortableFault(1, None)
                            value_69 = value_66.cells[value_68].get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_64, value_70)
                            _stmt_stack[-1].append(value_71)
                            local_t2p_l62_b3013a9588_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l62_b3013a9588_71)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_73 = local_t2p_l62_b3013a9588_71
                            if value_73 is None:
                                raise PortableFault(1, None)
                            value_74 = value_73.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = (value_74._fields[12].get() if value_74._addressed & (1 << 12) else value_74._fields[12])
                            if value_75:
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l53_5fc9cb59f5_0.get()
                                    _stmt_stack[-1].append(value_76)
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell("InvalidStateError")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l59_1390630493_27
                                    value_82 = value_81 + "The event is already being dispatched."
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_79, value_80, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    raise _Thrown("_exception_e18b50ad06c684", value_84, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_85 = None
                            try:
                                value_87 = local_t2p_l62_b3013a9588_71
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                value_86 = value_88
                            except PortableFault as value_89:
                                value_85 = value_89
                                value_86 = None
                            if value_85 is not None:
                                raise value_85
                            value_86._cell(8).value = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l58_6c79e4146d_22
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                            _stmt_stack[-1].append(value_92)
                            value_93 = value_92.tag
                            value_94 = value_93 == 7
                            value_95 = value_94
                            if value_94:
                                value_96 = local_t2p_l58_6c79e4146d_22
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                                _stmt_stack[-1].append(value_98)
                                if value_98.tag != 7:
                                    raise PortableFault(1, None)
                                value_99 = value_98._read(0)
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = (value_100._fields[5].get() if value_100._addressed & (1 << 5) else value_100._fields[5])
                                _stmt_stack[-1].append(value_101)
                                value_102 = _storage._read_tag_1ace6f09ebc9cd(value_101, _roots.operands[-1])
                                value_103 = value_102 == 37
                                value_95 = value_103
                            if value_95:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_104 = local_t2p_l53_5fc9cb59f5_0.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = local_t2p_l58_6c79e4146d_22
                                        if value_106 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_106.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = local_t2p_l62_b3013a9588_71
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_105, value_109, value_111)
                                        _stmt_stack[-1].append(value_112)
                                        local_t2p_l63_db453540ac_112 = value_112
                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_112)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_114 = local_t2p_l53_5fc9cb59f5_0.get()
                                        _stmt_stack[-1].append(value_114)
                                        if value_114 is None:
                                            raise PortableFault(1, None)
                                        value_115 = value_114.get()
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = (value_115._fields[6].get() if value_115._addressed & (1 << 6) else value_115._fields[6])
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = local_t2p_l62_b3013a9588_71
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l63_db453540ac_112
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        def value_121(capture0, capture1):
                                            def invoke():
                                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, capture0, capture1)
                                            def clone():
                                                value_122 = capture0.get()
                                                value_123 = _Cell(value_122)
                                                value_124 = capture1.get()
                                                value_125 = _Cell(value_124)
                                                return value_121(value_123, value_125)
                                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed), (state, capture0, capture1,))
                                        value_126 = _roots.keep(value_121(value_118, value_120))
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_127 = value_116.invoke(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        raise _Return(value_127)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_128 = local_t2p_l53_5fc9cb59f5_0.get()
                            _stmt_stack[-1].append(value_128)
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_129 = value_128.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = (value_129._fields[6].get() if value_129._addressed & (1 << 6) else value_129._fields[6])
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l58_6c79e4146d_22
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l62_b3013a9588_71
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            def value_135(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, capture0, capture1)
                                def clone():
                                    value_136 = capture0.get()
                                    value_137 = _Cell(value_136)
                                    value_138 = capture1.get()
                                    value_139 = _Cell(value_138)
                                    return value_135(value_137, value_139)
                                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d), (state, capture0, capture1,))
                            value_140 = _roots.keep(value_135(value_132, value_134))
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_141 = value_130.invoke(value_140)
                            _stmt_stack[-1].append(value_141)
                            raise _Return(value_141)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_142 = local_t2p_l55_88de113ff7_2.get()
                _stmt_stack[-1].append(value_142)
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142.get()
                _stmt_stack[-1].append(value_143)
                value_144 = 0.0
                if math.isnan(value_144):
                    value_144 = 0
                elif math.isinf(value_144):
                    value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                else:
                    value_144 = int(value_144)
                value_145 = int(value_144) & ((1 << 64) - 1)
                if value_145 < 0 or value_145 >= len(value_143.cells):
                    raise PortableFault(1, None)
                value_146 = value_143.cells[value_145].get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l59_1390630493_27
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_147, value_149)
                local_t2p_l64_adcd6ff785_150 = value_150
            except (_Return, _Thrown) as _stmt_error:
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
                value_152 = local_t2p_l55_88de113ff7_2.get()
                if value_152 is None:
                    raise PortableFault(1, None)
                value_153 = value_152.get()
                value_154 = 1.0
                if math.isnan(value_154):
                    value_154 = 0
                elif math.isinf(value_154):
                    value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                else:
                    value_154 = int(value_154)
                value_155 = int(value_154) & ((1 << 64) - 1)
                if value_155 < 0 or value_155 >= len(value_153.cells):
                    raise PortableFault(1, None)
                value_156 = value_153.cells[value_155].get()
                local_t2p_l65_f9c133897b_156 = value_156
                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_156)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l55_88de113ff7_2.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(2.0)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_159, value_160)
                _stmt_stack[-1].append(value_161)
                local_t2p_l66_5e235f308e_161 = value_161
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_161)
            except (_Return, _Thrown) as _stmt_error:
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
                value_163 = local_t2p_l65_f9c133897b_156
                value_164 = value_163.tag
                value_165 = value_164 != 7
                value_166 = value_165
                if value_165:
                    value_167 = local_t2p_l65_f9c133897b_156
                    value_168 = value_167.tag
                    value_169 = value_168 != 1
                    value_166 = value_169
                value_170 = value_166
                if value_166:
                    value_171 = local_t2p_l65_f9c133897b_156
                    value_172 = value_171.tag
                    value_173 = value_172 != 0
                    value_170 = value_173
                if value_170:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l59_1390630493_27
                        value_175 = value_174 + "parameter 2 is not of type 'Object'."
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_176)
                        _stmt_stack[-1].append(value_177)
                        raise _Return(value_177)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l67_c324e1f797_177 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l68_7c1e8a52bd_178 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l69_b7c6e616fa_179 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l70_df915044d4_180 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l71_410ee583b3_181 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_183)
                local_t2p_l72_8a8b358134_183 = _roots.bind(_Cell(value_183))
            except (_Return, _Thrown) as _stmt_error:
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
                value_185 = local_t2p_l66_5e235f308e_161
                value_186 = value_185.tag
                value_187 = value_186 == 7
                if value_187:
                    _stmt_stack.append([])
                    try:
                        value_188 = local_t2p_l66_5e235f308e_161
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell("capture")
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_189, value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                        local_t2p_l67_c324e1f797_177 = value_193
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_194 = local_t2p_l56_3eec12e389_3.get()
                        value_195 = value_194 == "addEventListener"
                        if value_195:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_196 = local_t2p_l66_5e235f308e_161
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell("once")
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                                    local_t2p_l68_7c1e8a52bd_178 = value_201
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_202 = local_t2p_l66_5e235f308e_161
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell("passive")
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_203, value_204)
                                    _stmt_stack[-1].append(value_205)
                                    local_t2p_l73_0c46b7f83c_205 = value_205
                                    _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_205)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_207 = local_t2p_l73_0c46b7f83c_205
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_208)
                                    local_t2p_l69_b7c6e616fa_179 = value_209
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_210 = local_t2p_l73_0c46b7f83c_205
                                    value_211 = value_210.tag
                                    value_212 = value_211 != 0
                                    local_t2p_l70_df915044d4_180 = value_212
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_213 = local_t2p_l66_5e235f308e_161
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell("signal")
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_214, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    local_t2p_l72_8a8b358134_183.value = value_216
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_217 = local_t2p_l72_8a8b358134_183.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = value_217.tag
                                    value_219 = value_218 != 0
                                    if value_219:
                                        def value_220():
                                            nonlocal local_t2p_l59_1390630493_27, local_t2p_l64_adcd6ff785_150, local_t2p_l67_c324e1f797_177, local_t2p_l68_7c1e8a52bd_178, local_t2p_l69_b7c6e616fa_179, local_t2p_l70_df915044d4_180, local_t2p_l71_410ee583b3_181
                                            with _roots.heap.statement_context:
                                                value_221 = local_t2p_l53_5fc9cb59f5_0.get()
                                                _stmt_stack[-1].append(value_221)
                                                if value_221 is None:
                                                    raise PortableFault(1, None)
                                                value_222 = value_221.get()
                                                _stmt_stack[-1].append(value_222)
                                                value_223 = (value_222._fields[7].get() if value_222._addressed & (1 << 7) else value_222._fields[7])
                                                _stmt_stack[-1].append(value_223)
                                                value_224 = local_t2p_l72_8a8b358134_183.get()
                                                _stmt_stack[-1].append(value_224)
                                                value_225 = local_t2p_l59_1390630493_27
                                                if value_223 is None:
                                                    raise PortableFault(1, None)
                                                value_226 = value_223.invoke(value_224, value_225)
                                                local_t2p_l71_410ee583b3_181 = value_226
                                        value_220()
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_227 = local_t2p_l66_5e235f308e_161
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_228)
                        local_t2p_l67_c324e1f797_177 = value_229
                    except (_Return, _Thrown) as _stmt_error:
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
                value_230 = local_t2p_l65_f9c133897b_156
                value_231 = value_230.tag
                value_232 = value_231 == 1
                value_233 = value_232
                if not value_232:
                    value_234 = local_t2p_l65_f9c133897b_156
                    value_235 = value_234.tag
                    value_236 = value_235 == 0
                    value_233 = value_236
                if value_233:
                    _stmt_stack.append([])
                    try:
                        value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_237)
                        raise _Return(value_237)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_238 = local_t2p_l71_410ee583b3_181
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_239)
                        raise _Return(value_239)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_240 = local_t2p_l56_3eec12e389_3.get()
                value_241 = value_240 == "addEventListener"
                value_242 = value_241
                if value_241:
                    value_243 = local_t2p_l70_df915044d4_180
                    value_244 = not (value_243)
                    value_242 = value_244
                value_245 = value_242
                if value_242:
                    value_246 = local_t2p_l53_5fc9cb59f5_0.get()
                    _stmt_stack[-1].append(value_246)
                    value_247 = _Cell(value_246)
                    _stmt_stack[-1].append(value_247)
                    value_248 = local_t2p_l58_6c79e4146d_22
                    if value_248 is None:
                        raise PortableFault(1, None)
                    value_249 = value_248.get()
                    _stmt_stack[-1].append(value_249)
                    value_250 = (value_249._fields[1].get() if value_249._addressed & (1 << 1) else value_249._fields[1])
                    _stmt_stack[-1].append(value_250)
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, value_247, value_251)
                    value_245 = value_252
                value_253 = value_245
                if value_245:
                    value_254 = local_t2p_l64_adcd6ff785_150
                    value_255 = value_254 == "wheel"
                    value_256 = value_255
                    if not value_255:
                        value_257 = local_t2p_l64_adcd6ff785_150
                        value_258 = value_257 == "mousewheel"
                        value_256 = value_258
                    value_259 = value_256
                    if not value_256:
                        value_260 = local_t2p_l64_adcd6ff785_150
                        value_261 = value_260 == "touchstart"
                        value_259 = value_261
                    value_262 = value_259
                    if not value_259:
                        value_263 = local_t2p_l64_adcd6ff785_150
                        value_264 = value_263 == "touchmove"
                        value_262 = value_264
                    value_253 = value_262
                if value_253:
                    try:
                        local_t2p_l69_b7c6e616fa_179 = True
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
                value_265 = local_t2p_l56_3eec12e389_3.get()
                value_266 = value_265 == "addEventListener"
                if value_266:
                    _stmt_stack.append([])
                    try:
                        value_267 = local_t2p_l72_8a8b358134_183.get()
                        _stmt_stack[-1].append(value_267)
                        value_268 = value_267.tag
                        value_269 = value_268 == 0
                        if value_269:
                            _stmt_stack.append([])
                            try:
                                value_270 = local_t2p_l58_6c79e4146d_22
                                value_271 = _Cell(value_270)
                                _stmt_stack[-1].append(value_271)
                                value_272 = local_t2p_l64_adcd6ff785_150
                                value_273 = _Cell(value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = local_t2p_l65_f9c133897b_156
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = local_t2p_l67_c324e1f797_177
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = local_t2p_l68_7c1e8a52bd_178
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = local_t2p_l69_b7c6e616fa_179
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_271, value_273, value_275, value_277, value_279, value_281)
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_283 = local_t2p_l53_5fc9cb59f5_0.get()
                                _stmt_stack[-1].append(value_283)
                                if value_283 is None:
                                    raise PortableFault(1, None)
                                value_284 = value_283.get()
                                _stmt_stack[-1].append(value_284)
                                value_285 = (value_284._fields[8].get() if value_284._addressed & (1 << 8) else value_284._fields[8])
                                _stmt_stack[-1].append(value_285)
                                value_286 = local_t2p_l72_8a8b358134_183.get()
                                _stmt_stack[-1].append(value_286)
                                value_287 = local_t2p_l58_6c79e4146d_22
                                value_288 = local_t2p_l64_adcd6ff785_150
                                value_289 = local_t2p_l65_f9c133897b_156
                                value_290 = local_t2p_l67_c324e1f797_177
                                value_291 = local_t2p_l68_7c1e8a52bd_178
                                value_292 = local_t2p_l69_b7c6e616fa_179
                                if value_285 is None:
                                    raise PortableFault(1, None)
                                value_293 = value_285.invoke(value_286, value_287, value_288, value_289, value_290, value_291, value_292)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_294 = local_t2p_l58_6c79e4146d_22
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l64_adcd6ff785_150
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = local_t2p_l65_f9c133897b_156
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = local_t2p_l67_c324e1f797_177
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_295, value_297, value_299, value_301)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_303 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_303)
                raise _Return(value_303)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c"
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l75_8904cfc5f1_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l76_7abea40ec6_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_5, value_7, value_9, value_12)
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l77_93acd82ba8_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l78_74f2c69a00_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l79_e582939d8a_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l80_57d75c6e32_3.get()
                        _stmt_stack[-1].append(value_8)
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l81_ac80d6242e_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l81_ac80d6242e_9)
                            value_12 = value_11
                        value_13 = _roots.keep(_WeakMap(state._heap))
                        def value_14():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, _Cell(argument0))
                            def clone():
                                return value_14()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122), (state, ))
                        value_15 = _roots.keep(value_14())
                        def value_16():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_16()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98), (state, ))
                        value_17 = _roots.keep(value_16())
                        def value_18():
                            def invoke(argument0, argument1, argument2, argument3, argument4, argument5, argument6):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                return value_18()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3), (state, ))
                        value_19 = _roots.keep(value_18())
                        value_20 = _roots.keep(Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(value_8, value_5, value_6, value_12, value_13, value_7, value_15, value_17, value_19))
                        local_t2p_l82_620cd159b2_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l82_620cd159b2_20)
                    value_23 = value_22
                local_t2p_l83_8862fa430a_23 = value_23
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l83_8862fa430a_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l78_74f2c69a00_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l84_b80febd6a6_34 = value_34
                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_34)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = _Cell("addEventListener")
                        value_37 = _Cell("removeEventListener")
                        value_38 = _Cell("dispatchEvent")
                        value_39 = _Vector([value_36, value_37, value_38], 3)
                        local_t2p_l85_d19e62c43f_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l85_d19e62c43f_39)
                    value_42 = value_41
                local_t2p_l86_e42fdd540d_42 = value_42
                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_42)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l87_b8501ed3b0_43 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_45 = local_t2p_l87_b8501ed3b0_43
                            value_46 = local_t2p_l86_e42fdd540d_42
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = len(value_47.cells)
                            value_49 = int(value_48) & ((1 << 64) - 1)
                            value_50 = float(value_49)
                            value_51 = value_45 < value_50
                            value_52 = value_51
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_52:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = local_t2p_l86_e42fdd540d_42
                                    if value_53 is None:
                                        raise PortableFault(1, None)
                                    value_54 = value_53.get()
                                    value_55 = local_t2p_l87_b8501ed3b0_43
                                    value_56 = value_55
                                    if math.isnan(value_56):
                                        value_56 = 0
                                    elif math.isinf(value_56):
                                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                                    else:
                                        value_56 = int(value_56)
                                    value_57 = int(value_56) & ((1 << 64) - 1)
                                    if value_57 < 0 or value_57 >= len(value_54.cells):
                                        raise PortableFault(1, None)
                                    value_58 = value_54.cells[value_57].get()
                                    local_t2p_l88_53a4f681e3_58 = value_58
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l84_b80febd6a6_34
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("EventTarget.prototype")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l88_53a4f681e3_58
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("value")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l83_8862fa430a_23
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l88_53a4f681e3_58
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    def value_70(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_71 = capture0.get()
                                            value_72 = _Cell(value_71)
                                            value_73 = capture1.get()
                                            value_74 = _Cell(value_73)
                                            return value_70(value_72, value_74)
                                        return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de), (state, capture0, capture1,))
                                    value_75 = _roots.keep(value_70(value_67, value_69))
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_61, value_62, value_64, value_65, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    local_t2p_l89_8ab40717a2_77 = _roots.bind(_Cell(value_77))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_79 = local_t2p_l78_74f2c69a00_1.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = value_79.tag
                                    value_81 = value_80 == 7
                                    if value_81:
                                        def value_82():
                                            nonlocal local_t2p_l87_b8501ed3b0_43, local_t2p_l88_53a4f681e3_58
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l90_7eadb0def4_82 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_84 = local_t2p_l90_7eadb0def4_82
                                                            value_85 = local_t2p_l78_74f2c69a00_1.get()
                                                            if value_85.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_86 = value_85._read(0)
                                                            if value_86 is None:
                                                                raise PortableFault(1, None)
                                                            value_87 = value_86.get()
                                                            value_88 = (value_87._fields[3].get() if value_87._addressed & (1 << 3) else value_87._fields[3])
                                                            if value_88 is None:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88.get()
                                                            value_90 = len(value_89.cells)
                                                            value_91 = int(value_90) & ((1 << 64) - 1)
                                                            value_92 = float(value_91)
                                                            value_93 = value_84 < value_92
                                                            value_94 = value_93
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_94:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_95 = local_t2p_l78_74f2c69a00_1.get()
                                                                    if value_95.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_96 = value_95._read(0)
                                                                    if value_96 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_97 = value_96.get()
                                                                    value_98 = (value_97._fields[3].get() if value_97._addressed & (1 << 3) else value_97._fields[3])
                                                                    if value_98 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_99 = value_98.get()
                                                                    value_100 = local_t2p_l90_7eadb0def4_82
                                                                    value_101 = value_100
                                                                    if math.isnan(value_101):
                                                                        value_101 = 0
                                                                    elif math.isinf(value_101):
                                                                        value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                                                    else:
                                                                        value_101 = int(value_101)
                                                                    value_102 = int(value_101) & ((1 << 64) - 1)
                                                                    if value_102 < 0 or value_102 >= len(value_99.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_103 = value_99.cells[value_102].get()
                                                                    local_t2p_l91_73f9084c56_103 = value_103
                                                                    _roots.scopes[-1].append(local_t2p_l91_73f9084c56_103)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l91_73f9084c56_103
                                                                    if value_105 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_105.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = value_107.tag
                                                                    value_109 = value_108 == 4
                                                                    value_110 = value_109
                                                                    if value_109:
                                                                        value_111 = local_t2p_l91_73f9084c56_103
                                                                        if value_111 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_112 = value_111.get()
                                                                        _stmt_stack[-1].append(value_112)
                                                                        value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                                                                        _stmt_stack[-1].append(value_113)
                                                                        if value_113.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_114 = value_113._read(0)
                                                                        value_115 = local_t2p_l88_53a4f681e3_58
                                                                        value_116 = value_114 == value_115
                                                                        value_110 = value_116
                                                                    if value_110:
                                                                        try:
                                                                            value_117 = None
                                                                            try:
                                                                                value_119 = local_t2p_l91_73f9084c56_103
                                                                                if value_119 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_120 = value_119.get()
                                                                                value_118 = value_120
                                                                            except PortableFault as value_121:
                                                                                value_117 = value_121
                                                                                value_118 = None
                                                                            value_122 = local_t2p_l89_8ab40717a2_77.get()
                                                                            if value_117 is not None:
                                                                                raise value_117
                                                                            value_118._cell(1).value = value_122
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_123 = None
                                                                            try:
                                                                                value_125 = local_t2p_l91_73f9084c56_103
                                                                                if value_125 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_126 = value_125.get()
                                                                                value_124 = value_126
                                                                            except PortableFault as value_127:
                                                                                value_123 = value_127
                                                                                value_124 = None
                                                                            if value_123 is not None:
                                                                                raise value_123
                                                                            value_124._cell(8).value = ""
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_128 = local_t2p_l90_7eadb0def4_82
                                                                value_129 = value_128 + 1.0
                                                                local_t2p_l90_7eadb0def4_82 = value_129
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_82()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_130 = local_t2p_l87_b8501ed3b0_43
                                value_131 = value_130 + 1.0
                                local_t2p_l87_b8501ed3b0_43 = value_131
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
                value_132 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(False)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_133, value_134, value_135)
                _stmt_stack[-1].append(value_136)
                local_t2p_l92_887e886a3b_136 = value_136
                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_136)
            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_138)
                value_139 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_138)
                _stmt_stack[-1].append(value_139)
                local_t2p_l93_bae8f70828_139 = value_139
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_139)
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = local_t2p_l92_887e886a3b_136
                value_142 = value_141.tag
                value_143 = value_142 == 7
                if value_143:
                    _stmt_stack.append([])
                    try:
                        value_144 = None
                        try:
                            value_146 = local_t2p_l92_887e886a3b_136
                            if value_146.tag != 7:
                                raise PortableFault(1, None)
                            value_147 = value_146._read(0)
                            _stmt_stack[-1].append(value_147)
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_148 = value_147.get()
                            _stmt_stack[-1].append(value_148)
                            value_145 = value_148
                        except PortableFault as value_149:
                            value_144 = value_149
                            value_145 = None
                        value_150 = _Cell("EventTarget")
                        _stmt_stack[-1].append(value_150)
                        def value_151():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_151()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976), (state, ))
                        value_152 = _roots.keep(value_151())
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l83_8862fa430a_23
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        def value_156(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_157 = capture0.get()
                                value_158 = _Cell(value_157)
                                return value_156(value_158)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31), (state, capture0,))
                        value_159 = _roots.keep(value_156(value_155))
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l93_bae8f70828_139
                        if value_161 is None:
                            raise PortableFault(1, None)
                        value_162 = value_161.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = (value_162._fields[2].get() if value_162._addressed & (1 << 2) else value_162._fields[2])
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_150, value_153, value_160, value_164])
                        _stmt_stack[-1].append(value_165)
                        if value_144 is not None:
                            raise value_144
                        value_145._cell(5).value = _storage._store_1ace6f09ebc9cd(value_145._cell(5).value, value_165)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_166 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("Event")
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(True)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_167, value_168, value_169)
                _stmt_stack[-1].append(value_170)
                local_t2p_l94_457d2acd90_170 = value_170
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_170)
            except (_Return, _Thrown) as _stmt_error:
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
                value_172 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("Event")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(False)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_173, value_174, value_175)
                _stmt_stack[-1].append(value_176)
                local_t2p_l95_83189293b8_176 = value_176
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_176)
            except (_Return, _Thrown) as _stmt_error:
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
                value_178 = _Cell("Event")
                _stmt_stack[-1].append(value_178)
                value_179 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_178)
                _stmt_stack[-1].append(value_179)
                local_t2p_l96_15cb31a92e_179 = value_179
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_179)
            except (_Return, _Thrown) as _stmt_error:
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
                value_181 = local_t2p_l95_83189293b8_176
                value_182 = value_181.tag
                value_183 = value_182 == 7
                if value_183:
                    _stmt_stack.append([])
                    try:
                        value_184 = None
                        try:
                            value_186 = local_t2p_l95_83189293b8_176
                            if value_186.tag != 7:
                                raise PortableFault(1, None)
                            value_187 = value_186._read(0)
                            _stmt_stack[-1].append(value_187)
                            if value_187 is None:
                                raise PortableFault(1, None)
                            value_188 = value_187.get()
                            _stmt_stack[-1].append(value_188)
                            value_185 = value_188
                        except PortableFault as value_189:
                            value_184 = value_189
                            value_185 = None
                        value_190 = _Cell("Event")
                        _stmt_stack[-1].append(value_190)
                        def value_191():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_191()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6), (state, ))
                        value_192 = _roots.keep(value_191())
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l83_8862fa430a_23
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        def value_196(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_197 = capture0.get()
                                value_198 = _Cell(value_197)
                                return value_196(value_198)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3), (state, capture0,))
                        value_199 = _roots.keep(value_196(value_195))
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = local_t2p_l96_15cb31a92e_179
                        if value_201 is None:
                            raise PortableFault(1, None)
                        value_202 = value_201.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = (value_202._fields[2].get() if value_202._addressed & (1 << 2) else value_202._fields[2])
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_190, value_193, value_200, value_204])
                        _stmt_stack[-1].append(value_205)
                        if value_184 is not None:
                            raise value_184
                        value_185._cell(5).value = _storage._store_1ace6f09ebc9cd(value_185._cell(5).value, value_205)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_206 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("SubmitEvent")
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(True)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_207, value_208, value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("SubmitEvent.prototype")
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell("submitter")
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell("get")
                _stmt_stack[-1].append(value_214)
                value_215 = local_t2p_l83_8862fa430a_23
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                def value_217(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_218 = capture0.get()
                        value_219 = _Cell(value_218)
                        return value_217(value_219)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9), (state, capture0,))
                value_220 = _roots.keep(value_217(value_216))
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_211, value_212, value_213, value_214, value_221)
                _stmt_stack[-1].append(value_222)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_223 = [_Cell(item) for item in ("type", "target", "srcElement", "currentTarget", "eventPhase", "bubbles", "cancelable", "composed", "defaultPrevented", "cancelBubble", "returnValue",)]
                        value_224 = _Vector(value_223, 11)
                        local_t2p_l97_710aa6b62f_224 = _roots.bind(_Cell(value_224))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_226 = _roots.keep(local_t2p_l97_710aa6b62f_224)
                    value_227 = value_226
                local_t2p_l98_fb80d8a83a_227 = value_227
                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_227)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l99_92f082e013_228 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_230 = local_t2p_l99_92f082e013_228
                            value_231 = local_t2p_l98_fb80d8a83a_227
                            if value_231 is None:
                                raise PortableFault(1, None)
                            value_232 = value_231.get()
                            value_233 = len(value_232.cells)
                            value_234 = int(value_233) & ((1 << 64) - 1)
                            value_235 = float(value_234)
                            value_236 = value_230 < value_235
                            value_237 = value_236
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_237:
                            break
                        try:
                            try:
                                value_238 = local_t2p_l98_fb80d8a83a_227
                                if value_238 is None:
                                    raise PortableFault(1, None)
                                value_239 = value_238.get()
                                value_240 = local_t2p_l99_92f082e013_228
                                value_241 = value_240
                                if math.isnan(value_241):
                                    value_241 = 0
                                elif math.isinf(value_241):
                                    value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                else:
                                    value_241 = int(value_241)
                                value_242 = int(value_241) & ((1 << 64) - 1)
                                if value_242 < 0 or value_242 >= len(value_239.cells):
                                    raise PortableFault(1, None)
                                value_243 = value_239.cells[value_242].get()
                                local_t2p_l100_b145b592de_243 = value_243
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_245 = local_t2p_l94_457d2acd90_170
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell("Event.prototype")
                                _stmt_stack[-1].append(value_247)
                                value_248 = local_t2p_l100_b145b592de_243
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = _Cell("get")
                                _stmt_stack[-1].append(value_250)
                                value_251 = local_t2p_l83_8862fa430a_23
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = local_t2p_l100_b145b592de_243
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                def value_255(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_256 = capture0.get()
                                        value_257 = _Cell(value_256)
                                        value_258 = capture1.get()
                                        value_259 = _Cell(value_258)
                                        return value_255(value_257, value_259)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff), (state, capture0, capture1,))
                                value_260 = _roots.keep(value_255(value_252, value_254))
                                value_261 = _Cell(value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_246, value_247, value_249, value_250, value_261)
                                _stmt_stack[-1].append(value_262)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_263 = local_t2p_l99_92f082e013_228
                                value_264 = value_263 + 1.0
                                local_t2p_l99_92f082e013_228 = value_264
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
                try:
                    local_t2p_l101_11840e347f_264 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_266 = local_t2p_l101_11840e347f_264
                            value_267 = value_266 < 2.0
                            value_268 = value_267
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_268:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_269 = local_t2p_l101_11840e347f_264
                                value_270 = value_269 == 0.0
                                if value_270:
                                    value_271 = "cancelBubble"
                                else:
                                    value_271 = "returnValue"
                                local_t2p_l102_cfdbf1cea5_271 = value_271
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_273 = local_t2p_l94_457d2acd90_170
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell("Event.prototype")
                                _stmt_stack[-1].append(value_275)
                                value_276 = local_t2p_l102_cfdbf1cea5_271
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = _Cell("set")
                                _stmt_stack[-1].append(value_278)
                                value_279 = local_t2p_l83_8862fa430a_23
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = local_t2p_l102_cfdbf1cea5_271
                                value_282 = _Cell(value_281)
                                _stmt_stack[-1].append(value_282)
                                def value_283(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_284 = capture0.get()
                                        value_285 = _Cell(value_284)
                                        value_286 = capture1.get()
                                        value_287 = _Cell(value_286)
                                        return value_283(value_285, value_287)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d), (state, capture0, capture1,))
                                value_288 = _roots.keep(value_283(value_280, value_282))
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_274, value_275, value_277, value_278, value_289)
                                _stmt_stack[-1].append(value_290)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_291 = local_t2p_l101_11840e347f_264
                                value_292 = value_291 + 1.0
                                local_t2p_l101_11840e347f_264 = value_292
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
                try:
                    local_t2p_l103_c6600a5705_292 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_294 = local_t2p_l103_c6600a5705_292
                            value_295 = value_294 < 3.0
                            value_296 = value_295
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_296:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_297 = local_t2p_l103_c6600a5705_292
                                value_298 = value_297 == 0.0
                                if value_298:
                                    value_299 = "preventDefault"
                                else:
                                    value_300 = local_t2p_l103_c6600a5705_292
                                    value_301 = value_300 == 1.0
                                    if value_301:
                                        value_302 = "stopPropagation"
                                    else:
                                        value_302 = "stopImmediatePropagation"
                                    value_299 = value_302
                                local_t2p_l104_7e36effbcb_302 = value_299
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_304 = local_t2p_l94_457d2acd90_170
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = _Cell("Event.prototype")
                                _stmt_stack[-1].append(value_306)
                                value_307 = local_t2p_l104_7e36effbcb_302
                                value_308 = _Cell(value_307)
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell("value")
                                _stmt_stack[-1].append(value_309)
                                value_310 = local_t2p_l83_8862fa430a_23
                                value_311 = _Cell(value_310)
                                _stmt_stack[-1].append(value_311)
                                value_312 = local_t2p_l104_7e36effbcb_302
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                def value_314(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_315 = capture0.get()
                                        value_316 = _Cell(value_315)
                                        value_317 = capture1.get()
                                        value_318 = _Cell(value_317)
                                        return value_314(value_316, value_318)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9), (state, capture0, capture1,))
                                value_319 = _roots.keep(value_314(value_311, value_313))
                                value_320 = _Cell(value_319)
                                _stmt_stack[-1].append(value_320)
                                value_321 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_305, value_306, value_308, value_309, value_320)
                                _stmt_stack[-1].append(value_321)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_322 = local_t2p_l103_c6600a5705_292
                                value_323 = value_322 + 1.0
                                local_t2p_l103_c6600a5705_292 = value_323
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
                value_324 = local_t2p_l94_457d2acd90_170
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell("Event.prototype")
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell("timeStamp")
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell("get")
                _stmt_stack[-1].append(value_328)
                value_329 = local_t2p_l83_8862fa430a_23
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                def value_331(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_332 = capture0.get()
                        value_333 = _Cell(value_332)
                        return value_331(value_333)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865), (state, capture0,))
                value_334 = _roots.keep(value_331(value_330))
                value_335 = _Cell(value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_325, value_326, value_327, value_328, value_335)
                _stmt_stack[-1].append(value_336)
            except (_Return, _Thrown) as _stmt_error:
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
                value_337 = local_t2p_l94_457d2acd90_170
                value_338 = _Cell(value_337)
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell("Event.prototype")
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell("composedPath")
                _stmt_stack[-1].append(value_340)
                value_341 = _Cell("value")
                _stmt_stack[-1].append(value_341)
                value_342 = local_t2p_l83_8862fa430a_23
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                def value_344(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_345 = capture0.get()
                        value_346 = _Cell(value_345)
                        return value_344(value_346)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da), (state, capture0,))
                value_347 = _roots.keep(value_344(value_343))
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_338, value_339, value_340, value_341, value_348)
                _stmt_stack[-1].append(value_349)
            except (_Return, _Thrown) as _stmt_error:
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
                value_350 = local_t2p_l83_8862fa430a_23
                _roots.operands[0].append(value_350)
                return value_350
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, local_t2p_l105_94afa48e74_0) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l106_ce297db04e_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l106_ce297db04e_1
                            value_4 = local_t2p_l105_94afa48e74_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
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
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l105_94afa48e74_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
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
                                value_20 = value_16.cells[value_19].get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_3e1b0d10f2(state, value_21)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_23 = local_t2p_l106_ce297db04e_1
                                value_24 = value_23 + 1.0
                                local_t2p_l106_ce297db04e_1 = value_24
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
                value_25 = None
                try:
                    value_27 = local_t2p_l105_94afa48e74_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                with _roots.heap.scope_context:
                    try:
                        value_30 = _Vector([], 0)
                        local_t2p_l107_4e12ac27c8_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l107_4e12ac27c8_30)
                    value_33 = value_32
                if value_25 is not None:
                    raise value_25
                value_26._cell(3).value = value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = None
                try:
                    value_36 = local_t2p_l105_94afa48e74_0.get()
                    _stmt_stack[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _stmt_stack[-1].append(value_37)
                    value_35 = value_37
                except PortableFault as value_38:
                    value_34 = value_38
                    value_35 = None
                value_39 = _roots.keep(_WeakMap(state._heap))
                if value_34 is not None:
                    raise value_34
                value_35._cell(4).value = value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l108_d9cd7b3475_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l109_9cb708f1bd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l112_d2555c70f0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = True
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l116_1b5eaeac14_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, local_t2p_l117_eddef7ff3e_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0,)) as _roots:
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

def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, local_t2p_l118_0f6ac37989_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122"
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: browser AbortSignal owner is not installed")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, local_t2p_l126_a538c967b7_5, local_t2p_l127_ca7e0756c7_6) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3, local_t2p_l125_dfc203f750_4, local_t2p_l126_a538c967b7_5, local_t2p_l127_ca7e0756c7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("t2p: browser AbortSignal owner is not installed")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
                _stmt_stack[-1].append(value_9)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de"
    with state._heap.frame(state, (local_t2p_l128_3a025aedb1_0, local_t2p_l129_56603719a4_1, local_t2p_l130_57da4bd172_2, local_t2p_l131_8161343142_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l128_3a025aedb1_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l130_57da4bd172_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l131_8161343142_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l129_56603719a4_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_6, value_8, value_10, value_12)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'EventTarget': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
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

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31"
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l134_a802cd0be7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l135_096085a258_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_5, value_7)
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
            try:
                value_9 = local_t2p_l135_096085a258_1.get()
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = True
    with state._heap.frame(state, (local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Event': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l142_7614050236_3 = "Failed to construct 'Event': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l142_7614050236_3
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_6, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = 0.0
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_15 = value_12.cells[value_14].get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l142_7614050236_3
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_16, value_18)
                local_t2p_l143_6d81c35155_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l141_870182163f_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l144_afba9a0f90_24 = value_24
                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l144_afba9a0f90_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l142_7614050236_3
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, value_27, value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l144_afba9a0f90_24
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("bubbles")
                _stmt_stack[-1].append(value_33)
                value_34 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                local_t2p_l145_0cd52f4c23_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l144_afba9a0f90_24
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("cancelable")
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                local_t2p_l146_e0c98ecf34_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l144_afba9a0f90_24
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("composed")
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                local_t2p_l147_f90dc91665_50 = value_50
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("Event")
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l143_6d81c35155_19
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l145_0cd52f4c23_36
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l146_e0c98ecf34_43
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l147_f90dc91665_50
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_53, value_54, value_56, value_58, value_60, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l148_6d4368a803_64 = value_64
                _roots.scopes[-1].append(local_t2p_l148_6d4368a803_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l148_6d4368a803_64
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                _stmt_stack[-1].append(value_68)
                value_69 = value_68.tag
                value_70 = value_69 == 7
                value_71 = value_70
                if value_70:
                    value_72 = local_t2p_l140_e536a2cffc_1.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72.tag
                    value_74 = value_73 == 7
                    value_71 = value_74
                if value_71:
                    try:
                        value_75 = None
                        try:
                            value_77 = local_t2p_l148_6d4368a803_64
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            value_79 = (value_78._fields[3].get() if value_78._addressed & (1 << 3) else value_78._fields[3])
                            if value_79.tag != 7:
                                raise PortableFault(1, None)
                            value_80 = value_79._read(0)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_76 = value_81
                        except PortableFault as value_82:
                            value_75 = value_82
                            value_76 = None
                        value_83 = local_t2p_l140_e536a2cffc_1.get()
                        if value_83.tag != 7:
                            raise PortableFault(1, None)
                        value_84 = value_83._read(0)
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                        if value_75 is not None:
                            raise value_75
                        value_76._cell(0).value = value_86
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
                value_87 = local_t2p_l148_6d4368a803_64
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                value_89 = (value_88._fields[3].get() if value_88._addressed & (1 << 3) else value_88._fields[3])
                _roots.operands[0].append(value_89)
                return value_89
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = True
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l149_a3697c3e83_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l150_e87f8ce08f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l152_3241db987f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l152_3241db987f_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l152_3241db987f_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_14)
                        _stmt_stack[-1].append(value_15)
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
                value_16 = local_t2p_l152_3241db987f_8
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = True
    with state._heap.frame(state, (local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l153_32630c5be0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l155_a896252f35_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l157_50fb04dc1b_9 = value_9
                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l154_d6377fcd0c_1.get()
                value_12 = value_11 == "type"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l157_50fb04dc1b_9
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l154_d6377fcd0c_1.get()
                value_19 = value_18 == "target"
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l154_d6377fcd0c_1.get()
                    value_22 = value_21 == "srcElement"
                    value_20 = value_22
                if value_20:
                    try:
                        value_23 = local_t2p_l157_50fb04dc1b_9
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        value_25 = (value_24._fields[9].get() if value_24._addressed & (1 << 9) else value_24._fields[9])
                        _roots.operands[0].append(value_25)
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
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l154_d6377fcd0c_1.get()
                value_27 = value_26 == "currentTarget"
                if value_27:
                    try:
                        value_28 = local_t2p_l157_50fb04dc1b_9
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l154_d6377fcd0c_1.get()
                value_32 = value_31 == "eventPhase"
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l157_50fb04dc1b_9
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[11].get() if value_34._addressed & (1 << 11) else value_34._fields[11])
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l154_d6377fcd0c_1.get()
                value_39 = value_38 == "bubbles"
                if value_39:
                    value_41 = local_t2p_l157_50fb04dc1b_9
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = (value_42._fields[5].get() if value_42._addressed & (1 << 5) else value_42._fields[5])
                    value_40 = value_43
                else:
                    value_44 = local_t2p_l154_d6377fcd0c_1.get()
                    value_45 = value_44 == "cancelable"
                    if value_45:
                        value_47 = local_t2p_l157_50fb04dc1b_9
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                        value_46 = value_49
                    else:
                        value_50 = local_t2p_l154_d6377fcd0c_1.get()
                        value_51 = value_50 == "composed"
                        if value_51:
                            value_53 = local_t2p_l157_50fb04dc1b_9
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = (value_54._fields[7].get() if value_54._addressed & (1 << 7) else value_54._fields[7])
                            value_52 = value_55
                        else:
                            value_56 = local_t2p_l154_d6377fcd0c_1.get()
                            value_57 = value_56 == "defaultPrevented"
                            if value_57:
                                value_59 = local_t2p_l157_50fb04dc1b_9
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[14].get() if value_60._addressed & (1 << 14) else value_60._fields[14])
                                value_58 = value_61
                            else:
                                value_62 = local_t2p_l154_d6377fcd0c_1.get()
                                value_63 = value_62 == "cancelBubble"
                                if value_63:
                                    value_65 = local_t2p_l157_50fb04dc1b_9
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = (value_66._fields[16].get() if value_66._addressed & (1 << 16) else value_66._fields[16])
                                    value_64 = value_67
                                else:
                                    value_68 = local_t2p_l157_50fb04dc1b_9
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = (value_69._fields[14].get() if value_69._addressed & (1 << 14) else value_69._fields[14])
                                    value_71 = not (value_70)
                                    value_64 = value_71
                                value_58 = value_64
                            value_52 = value_58
                        value_46 = value_52
                    value_40 = value_46
                value_72 = _Cell(value_40)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_72)
                _stmt_stack[-1].append(value_73)
                _roots.operands[0].append(value_73)
                return value_73
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, unit_978244ecfe9e, unit_ac73ed8aef22, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l160_dba3228c45_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l162_8080691cd2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l161_56399994a4_3.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 == 0.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: zero-argument Event setter needs its original protocol")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l159_6525af1b89_1.get()
                value_20 = value_19 == "cancelBubble"
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l161_56399994a4_3.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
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
                        value_25 = value_22.cells[value_24].get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                        if value_27:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l162_8080691cd2_9
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_29, value_30)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l161_56399994a4_3.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = 0.0
                        if math.isnan(value_34):
                            value_34 = 0
                        elif math.isinf(value_34):
                            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                        else:
                            value_34 = int(value_34)
                        value_35 = int(value_34) & ((1 << 64) - 1)
                        if value_35 < 0 or value_35 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_36 = value_33.cells[value_35].get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                        value_39 = not (value_38)
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l162_8080691cd2_9
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_41)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l163_2b47db7f96_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l165_e9f40e69ab_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l167_539316a31d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l167_539316a31d_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l164_eedf7b2887_1.get()
                value_12 = value_11 == "preventDefault"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l167_539316a31d_9
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l167_539316a31d_9
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l164_eedf7b2887_1.get()
                        value_19 = value_18 == "stopImmediatePropagation"
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_17, value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, local_t2p_l170_ee05324780_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = True
    with state._heap.frame(state, (local_t2p_l168_b0cb593167_0, local_t2p_l169_cfb1510321_1, local_t2p_l170_ee05324780_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l168_b0cb593167_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l169_cfb1510321_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l171_a234491217_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l172_329f1406cf_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l174_40543aba3e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_8)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = _Vector([], 0)
                        local_t2p_l175_9a4619eb6b_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l175_9a4619eb6b_10)
                    value_13 = value_12
                local_t2p_l176_e12fe5541c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_13)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l177_6943ff4e80_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l177_6943ff4e80_14
                            value_17 = local_t2p_l174_40543aba3e_8
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[20].get() if value_18._addressed & (1 << 20) else value_18._fields[20])
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_16 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l176_e12fe5541c_13
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l174_40543aba3e_8
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[20].get() if value_29._addressed & (1 << 20) else value_29._fields[20])
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l177_6943ff4e80_14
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
                                value_35 = value_31.cells[value_34].get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = value_27.capacity
                                try:
                                    value_27.cells.append(_Cell(value_35))
                                    value_37 = len(value_27.cells)
                                    value_27.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                                    if value_27.capacity != value_36:
                                        value_27.owner = object()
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
                                value_38 = local_t2p_l177_6943ff4e80_14
                                value_39 = value_38 + 1.0
                                local_t2p_l177_6943ff4e80_14 = value_39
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
                value_40 = local_t2p_l176_e12fe5541c_13
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f(state):
    "Generated function: fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f"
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
