# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663635373636353665373437333566373437335f7334613733343237323666373737333635373234353736363536653734373335663331333333363339"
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
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, local_t2p_l6220_c3407b22d3_0, local_t2p_l6221_c61fbb334e_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a = True
    with state._heap.frame(state, (local_t2p_l6220_c3407b22d3_0, local_t2p_l6221_c61fbb334e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6222_26858ad79b_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l6222_26858ad79b_2
                            value_5 = local_t2p_l6220_c3407b22d3_0.get()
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
                                value_14 = local_t2p_l6220_c3407b22d3_0.get()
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
                                value_18 = local_t2p_l6222_26858ad79b_2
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
                                value_24 = _storage._copy_722c8d56560652(value_23, False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l6221_c61fbb334e_1.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_25, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l6220_c3407b22d3_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l6222_26858ad79b_2
                                        value_35 = value_34
                                        if math.isnan(value_35):
                                            value_35 = 0
                                        elif math.isinf(value_35):
                                            value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                        else:
                                            value_35 = int(value_35)
                                        value_36 = int(value_35) & ((1 << 64) - 1)
                                        if value_36 < 0 or value_36 >= len(value_33.cells):
                                            raise PortableFault(1, None)
                                        value_37 = value_33.cells[value_36].get()
                                        _roots.operands[0].append(value_37)
                                        return value_37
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
                                value_38 = local_t2p_l6222_26858ad79b_2
                                value_39 = value_38 + 1.0
                                local_t2p_l6222_26858ad79b_2 = value_39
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
                value_40 = local_t2p_l6221_c61fbb334e_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                value_42 = value_41 == 7
                value_43 = value_42
                if value_42:
                    value_44 = local_t2p_l6221_c61fbb334e_1.get()
                    _stmt_stack[-1].append(value_44)
                    if value_44.tag != 7:
                        raise PortableFault(1, None)
                    value_45 = value_44._read(0)
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
                    _stmt_stack[-1].append(value_47)
                    value_48 = _storage._read_tag_bd2038ed2e069f(value_47, _roots.operands[-1])
                    value_49 = value_48 == 37
                    value_43 = value_49
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l6220_c3407b22d3_0.get()
                        _stmt_stack[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6221_c61fbb334e_1.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("Node")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_53, value_56, value_57)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_59 = local_t2p_l6220_c3407b22d3_0.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l6221_c61fbb334e_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        _roots.operands[0].append(value_64)
                        return value_64
                    except (_Return, _Thrown) as _stmt_error:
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
                value_65 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_65)
                _stmt_stack[-1].append(value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l6220_c3407b22d3_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_68, value_72)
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, local_t2p_l6223_94d16c3d1c_0, local_t2p_l6224_2da8b65d40_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711 = True
    with state._heap.frame(state, (local_t2p_l6223_94d16c3d1c_0, local_t2p_l6224_2da8b65d40_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6224_2da8b65d40_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6223_94d16c3d1c_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_62be56debf(state, value_5, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l6225_839fc4116e_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6225_839fc4116e_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = None
                try:
                    value_14 = local_t2p_l6225_839fc4116e_10
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = local_t2p_l6223_94d16c3d1c_0.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                if value_12 is not None:
                    raise value_12
                value_13._cell(0).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l6223_94d16c3d1c_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6225_839fc4116e_10
                value_25 = value_23.capacity
                try:
                    value_23.cells.append(_Cell(value_24))
                    value_26 = len(value_23.cells)
                    value_23.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                    if value_23.capacity != value_25:
                        value_23.owner = object()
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
                value_27 = local_t2p_l6225_839fc4116e_10
                _roots.operands[0].append(value_27)
                return value_27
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
def fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, local_t2p_l6226_de3416b131_0, local_t2p_l6227_a261e05bee_1):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd, unit_b33da46ed721, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd = True
    with state._heap.frame(state, (local_t2p_l6226_de3416b131_0, local_t2p_l6227_a261e05bee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6227_a261e05bee_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l6226_de3416b131_0.get()
                            _stmt_stack[-1].append(value_6)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l6227_a261e05bee_1.get()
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
                            local_t2p_l6228_2b96927eaa_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l6228_2b96927eaa_14)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_16 = local_t2p_l6228_2b96927eaa_14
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
                                    value_22 = local_t2p_l6228_2b96927eaa_14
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
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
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
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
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
def fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, local_t2p_l6229_c54c80e097_0, local_t2p_l6230_fd67e717fd_1, local_t2p_l6231_b27167efae_2, local_t2p_l6232_634a09f3a9_3, local_t2p_l6233_7ba1ab34af_4, local_t2p_l6234_4d36006db0_5, local_t2p_l6235_1dcd85f26c_6):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2"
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
    with state._heap.frame(state, (local_t2p_l6229_c54c80e097_0, local_t2p_l6230_fd67e717fd_1, local_t2p_l6231_b27167efae_2, local_t2p_l6232_634a09f3a9_3, local_t2p_l6233_7ba1ab34af_4, local_t2p_l6234_4d36006db0_5, local_t2p_l6235_1dcd85f26c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6229_c54c80e097_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6230_fd67e717fd_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_11, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l6236_08bc91a1e9_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l6236_08bc91a1e9_21.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 == 7
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l6236_08bc91a1e9_21.get()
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
                        value_27._cell(10).value = True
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
                value_32 = local_t2p_l6236_08bc91a1e9_21.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6231_b27167efae_2.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6232_634a09f3a9_3.get()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6233_7ba1ab34af_4.get()
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6234_4d36006db0_5.get()
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6235_1dcd85f26c_6.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_55c59c89db(state, value_34, value_36, value_38, value_40, value_42, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l6237_abbfd0bd7d_45 = value_45
                _roots.scopes[-1].append(local_t2p_l6237_abbfd0bd7d_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l6236_08bc91a1e9_21.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                value_49 = value_48 == 7
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l6229_c54c80e097_0.get()
                        _stmt_stack[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[4].get() if value_51._addressed & (1 << 4) else value_51._fields[4])
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l6236_08bc91a1e9_21.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53.tag != 7:
                            raise PortableFault(1, None)
                        value_54 = value_53._read(0)
                        _stmt_stack[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = local_t2p_l6237_abbfd0bd7d_45
                                value_56 = _Cell(value_55)
                                value_57 = _Vector([value_56], 1)
                                local_t2p_l6238_639404409c_57 = _roots.bind(_Cell(value_57))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = _roots.keep(local_t2p_l6238_639404409c_57)
                            value_60 = value_59
                        if not isinstance(value_52, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_52.check(state._heap, value_54, 1, "t2p: invalid weak-table handle")
                        value_52.set_entry(value_54, value_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = _Cell("Event.instance")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_6fffc10900(state, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l6239_325ec038f4_62 = value_62
                _roots.scopes[-1].append(local_t2p_l6239_325ec038f4_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l6236_08bc91a1e9_21.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _storage._read_tag_722c8d56560652(value_64, _roots.operands[-1])
                value_66 = value_65 == 7
                if value_66:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l6240_f95bc8cd60_66 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_68 = local_t2p_l6240_f95bc8cd60_66
                                    value_69 = local_t2p_l6239_325ec038f4_62
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = len(value_70.cells)
                                    value_72 = int(value_71) & ((1 << 64) - 1)
                                    value_73 = float(value_72)
                                    value_74 = value_68 < value_73
                                    value_75 = value_74
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_75:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_76 = local_t2p_l6239_325ec038f4_62
                                            if value_76 is None:
                                                raise PortableFault(1, None)
                                            value_77 = value_76.get()
                                            value_78 = local_t2p_l6240_f95bc8cd60_66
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
                                            value_81 = value_77.cells[value_80].get()
                                            local_t2p_l6241_93a3db1c0e_81 = _roots.bind(_Cell(value_81))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_83 = local_t2p_l6241_93a3db1c0e_81.get()
                                            _stmt_stack[-1].append(value_83)
                                            if value_83 is None:
                                                raise PortableFault(1, None)
                                            value_84 = value_83.get()
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                            value_86 = value_85 == "isTrusted"
                                            if value_86:
                                                def value_87():
                                                    nonlocal local_t2p_l6240_f95bc8cd60_66
                                                    with _roots.heap.statement_context:
                                                        value_88 = local_t2p_l6236_08bc91a1e9_21.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        if value_88.tag != 7:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88._read(0)
                                                        _stmt_stack[-1].append(value_89)
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                                        _stmt_stack[-1].append(value_91)
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l6241_93a3db1c0e_81.get()
                                                                _stmt_stack[-1].append(value_93)
                                                                if value_93 is None:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93.get()
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                                                value_96 = _Cell(value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_96)
                                                                _stmt_stack[-1].append(value_97)
                                                                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = local_t2p_l6241_93a3db1c0e_81.get()
                                                                _stmt_stack[-1].append(value_99)
                                                                if value_99 is None:
                                                                    raise PortableFault(1, None)
                                                                value_100 = value_99.get()
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = (value_100._fields[9].get() if value_100._addressed & (1 << 9) else value_100._fields[9])
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = _Cell(value_101)
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = local_t2p_l6229_c54c80e097_0.get()
                                                                _stmt_stack[-1].append(value_103)
                                                                value_104 = _Cell(value_103)
                                                                _stmt_stack[-1].append(value_104)
                                                                def value_105(capture0):
                                                                    def invoke(argument1, argument2):
                                                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, capture0, _Cell(argument1), _Cell(argument2))
                                                                    def clone():
                                                                        value_106 = capture0.get()
                                                                        value_107 = _Cell(value_106)
                                                                        return value_105(value_107)
                                                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c), (state, capture0,))
                                                                value_108 = _roots.keep(value_105(value_104))
                                                                value_109 = _Cell(value_108)
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, value_102, value_109)
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = local_t2p_l6241_93a3db1c0e_81.get()
                                                                _stmt_stack[-1].append(value_112)
                                                                if value_112 is None:
                                                                    raise PortableFault(1, None)
                                                                value_113 = value_112.get()
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = (value_113._fields[2].get() if value_113._addressed & (1 << 2) else value_113._fields[2])
                                                                value_115 = local_t2p_l6241_93a3db1c0e_81.get()
                                                                _stmt_stack[-1].append(value_115)
                                                                if value_115 is None:
                                                                    raise PortableFault(1, None)
                                                                value_116 = value_115.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = (value_116._fields[4].get() if value_116._addressed & (1 << 4) else value_116._fields[4])
                                                                value_118 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_97, value_98, value_110, value_111, True, value_114, False, value_117, ""))
                                                                local_t2p_l6242_0f3e9f2cd1_118 = _roots.bind(_Cell(value_118))
                                                            value_120 = _roots.keep(local_t2p_l6242_0f3e9f2cd1_118)
                                                            value_121 = value_120
                                                        value_122 = value_92.capacity
                                                        try:
                                                            value_92.cells.append(_Cell(value_121))
                                                            value_123 = len(value_92.cells)
                                                            value_92.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                                                            if value_92.capacity != value_122:
                                                                value_92.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_87()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_124 = local_t2p_l6240_f95bc8cd60_66
                                        value_125 = value_124 + 1.0
                                        local_t2p_l6240_f95bc8cd60_66 = value_125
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
                value_126 = local_t2p_l6237_abbfd0bd7d_45
                _roots.operands[0].append(value_126)
                return value_126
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
def fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, local_t2p_l6243_ca3ae49ea7_0, local_t2p_l6244_e26f7ff7cf_1) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e"
    global _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e = True
    with state._heap.frame(state, (local_t2p_l6243_ca3ae49ea7_0, local_t2p_l6244_e26f7ff7cf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6243_ca3ae49ea7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l6243_ca3ae49ea7_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 != 0
                    value_6 = value_9
                value_10 = value_6
                if value_6:
                    value_11 = local_t2p_l6243_ca3ae49ea7_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l6244_e26f7ff7cf_1.get()
                        value_15 = value_14 + "The provided value is not of type 'EventInit'."
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
def fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, local_t2p_l6245_01f462cd09_0, local_t2p_l6246_cf97d302ca_1):
    "Generated function: fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f"
    global _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f = True
    with state._heap.frame(state, (local_t2p_l6245_01f462cd09_0, local_t2p_l6246_cf97d302ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6245_01f462cd09_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    value_7 = local_t2p_l6245_01f462cd09_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._copy_722c8d56560652(value_7, False)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l6246_cf97d302ca_1.get()
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_11)
                    _stmt_stack[-1].append(value_12)
                    value_6 = value_12
                else:
                    value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_13)
                    value_6 = value_13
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
def fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, local_t2p_l6247_14d0fd7388_0, local_t2p_l6248_2170c3a652_1, local_t2p_l6249_84d9916c0c_2):
    "Generated function: fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4"
    global _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4, unit_557cc4ea44b0, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4 = True
    with state._heap.frame(state, (local_t2p_l6247_14d0fd7388_0, local_t2p_l6248_2170c3a652_1, local_t2p_l6249_84d9916c0c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l6250_24f45a259e_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l6250_24f45a259e_4)
                    value_7 = value_6
                local_t2p_l6251_4561e5f72d_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l6247_14d0fd7388_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6248_2170c3a652_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("Node")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_12, value_15, value_16)
                local_t2p_l6252_95add26d2c_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l6252_95add26d2c_17
                        value_20 = value_19 >= 0.0
                        value_21 = value_20
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_21:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l6251_4561e5f72d_7.get()
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l6247_14d0fd7388_0.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l6247_14d0fd7388_0.get()
                            _stmt_stack[-1].append(value_26)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l6252_95add26d2c_17
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_29, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_25, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = value_23.capacity
                            try:
                                value_23.cells.append(_Cell(value_34))
                                value_36 = len(value_23.cells)
                                value_23.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                                if value_23.capacity != value_35:
                                    value_23.owner = object()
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
                            value_37 = local_t2p_l6252_95add26d2c_17
                            value_38 = value_37 == 0.0
                            if value_38:
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l6249_84d9916c0c_2.get()
                                    _stmt_stack[-1].append(value_39)
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = (value_40._fields[4].get() if value_40._addressed & (1 << 4) else value_40._fields[4])
                                    value_42 = value_41 != "load"
                                    value_43 = value_42
                                    if value_42:
                                        value_44 = local_t2p_l6247_14d0fd7388_0.get()
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = (value_47._fields[6].get() if value_47._addressed & (1 << 6) else value_47._fields[6])
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                                        value_50 = value_49 != 1
                                        value_43 = value_50
                                    if value_43:
                                        def value_51():
                                            nonlocal local_t2p_l6252_95add26d2c_17
                                            with _roots.heap.statement_context:
                                                value_52 = local_t2p_l6251_4561e5f72d_7.get()
                                                _stmt_stack[-1].append(value_52)
                                                if value_52 is None:
                                                    raise PortableFault(1, None)
                                                value_53 = value_52.get()
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = local_t2p_l6247_14d0fd7388_0.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _Cell(value_54)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = local_t2p_l6247_14d0fd7388_0.get()
                                                _stmt_stack[-1].append(value_56)
                                                if value_56 is None:
                                                    raise PortableFault(1, None)
                                                value_57 = value_56.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                                                _stmt_stack[-1].append(value_58)
                                                if value_58 is None:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58.get()
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = (value_59._fields[6].get() if value_59._addressed & (1 << 6) else value_59._fields[6])
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _storage._copy_722c8d56560652(value_60, False)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_55, value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = value_53.capacity
                                                try:
                                                    value_53.cells.append(_Cell(value_63))
                                                    value_65 = len(value_53.cells)
                                                    value_53.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                                                    if value_53.capacity != value_64:
                                                        value_53.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_51()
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
                            value_66 = local_t2p_l6247_14d0fd7388_0.get()
                            _stmt_stack[-1].append(value_66)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                            _stmt_stack[-1].append(value_68)
                            if value_68 is None:
                                raise PortableFault(1, None)
                            value_69 = value_68.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l6252_95add26d2c_17
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_71, value_73)
                            _stmt_stack[-1].append(value_74)
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                            local_t2p_l6252_95add26d2c_17 = value_76
                        except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l6251_4561e5f72d_7.get()
                _roots.operands[0].append(value_77)
                return value_77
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
def fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, local_t2p_l6253_861af21cf2_0, local_t2p_l6254_63ad7718ea_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17"
    global _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17 = True
    with state._heap.frame(state, (local_t2p_l6253_861af21cf2_0, local_t2p_l6254_63ad7718ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6254_63ad7718ea_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6253_861af21cf2_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_5, value_10)
                if value_11:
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
                value_12 = local_t2p_l6254_63ad7718ea_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 != 7
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l6254_63ad7718ea_1.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._read_tag_bd2038ed2e069f(value_19, _roots.operands[-1])
                    value_21 = value_20 != 37
                    value_15 = value_21
                if value_15:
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
                value_22 = local_t2p_l6253_861af21cf2_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6254_63ad7718ea_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("Node")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_25, value_28, value_29)
                local_t2p_l6255_61f04f4f02_30 = value_30
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l6253_861af21cf2_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(0.0)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("html")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_37, value_38, value_39)
                local_t2p_l6256_48c2c389f6_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l6256_48c2c389f6_40
                value_43 = value_42 < 0.0
                if value_43:
                    value_45 = -(1.0)
                    value_44 = value_45
                else:
                    value_46 = local_t2p_l6253_861af21cf2_0.get()
                    _stmt_stack[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _stmt_stack[-1].append(value_47)
                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                    _stmt_stack[-1].append(value_48)
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l6256_48c2c389f6_40
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell("body")
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_51, value_53, value_54)
                    value_44 = value_55
                local_t2p_l6257_6463b6b031_55 = value_44
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l6255_61f04f4f02_30
                value_58 = value_57 == 0.0
                value_59 = value_58
                if not value_58:
                    value_60 = local_t2p_l6255_61f04f4f02_30
                    value_61 = local_t2p_l6256_48c2c389f6_40
                    value_62 = value_60 == value_61
                    value_59 = value_62
                value_63 = value_59
                if not value_59:
                    value_64 = local_t2p_l6255_61f04f4f02_30
                    value_65 = local_t2p_l6257_6463b6b031_55
                    value_66 = value_64 == value_65
                    value_63 = value_66
                return value_63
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

def fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d(state, local_t2p_l6258_5860ca55ca_0, local_t2p_l6259_bacbc054ca_1, local_t2p_l6260_c933b56b4c_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserNative_b2e235098d"
    with state._heap.frame(state, (local_t2p_l6258_5860ca55ca_0, local_t2p_l6259_bacbc054ca_1, local_t2p_l6260_c933b56b4c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6258_5860ca55ca_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Event")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6260_c933b56b4c_2.get()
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
                local_t2p_l6261_7b2fc3383d_13 = value_13
                _roots.scopes[-1].append(local_t2p_l6261_7b2fc3383d_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l6258_5860ca55ca_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6259_bacbc054ca_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l6261_7b2fc3383d_13
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_16, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, local_t2p_l6262_cca46fd89e_0, local_t2p_l6263_902f47f3b0_1, local_t2p_l6264_453cf0ff26_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032"
    with state._heap.frame(state, (local_t2p_l6262_cca46fd89e_0, local_t2p_l6263_902f47f3b0_1, local_t2p_l6264_453cf0ff26_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6262_cca46fd89e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6263_902f47f3b0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6264_453cf0ff26_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_5, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l6265_71da0ec888_11 = value_11
                _roots.scopes[-1].append(local_t2p_l6265_71da0ec888_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l6262_cca46fd89e_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6264_453cf0ff26_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6265_71da0ec888_11
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, capture0, capture1)
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_20(value_22, value_24)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9), (state, capture0, capture1,))
                value_25 = _roots.keep(value_20(value_17, value_19))
                if value_15 is None:
                    raise PortableFault(1, None)
                value_26 = value_15.invoke(value_25)
                _stmt_stack[-1].append(value_26)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, local_t2p_l6266_e2b8a06d0c_0, local_t2p_l6267_3b5669b2c8_1, local_t2p_l6268_4601fe3912_2) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38, unit_557cc4ea44b0, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38 = True
    with state._heap.frame(state, (local_t2p_l6266_e2b8a06d0c_0, local_t2p_l6267_3b5669b2c8_1, local_t2p_l6268_4601fe3912_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6268_4601fe3912_2.get()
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
                value_7 = local_t2p_l6266_e2b8a06d0c_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                local_t2p_l6269_c7218f3067_11 = value_11
                _roots.scopes[-1].append(local_t2p_l6269_c7218f3067_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l6269_c7218f3067_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6267_3b5669b2c8_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSubmitOwner__4c70461ac7(state, value_14, value_16)
                local_t2p_l6270_83671160af_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l6270_83671160af_17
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
                value_21 = local_t2p_l6269_c7218f3067_11
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6270_83671160af_17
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
                    value_30 = local_t2p_l6269_c7218f3067_11
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l6267_3b5669b2c8_1.get()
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
                        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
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
                value_40 = local_t2p_l6266_e2b8a06d0c_0.get()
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
                local_t2p_l6271_d6e4e84a2d_48 = value_48
                _roots.scopes[-1].append(local_t2p_l6271_d6e4e84a2d_48)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_52 = local_t2p_l6271_d6e4e84a2d_48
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
                    value_57 = local_t2p_l6271_d6e4e84a2d_48
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57.get()
                    _stmt_stack[-1].append(value_58)
                    value_56 = value_58
                except PortableFault as value_59:
                    value_55 = value_59
                    value_56 = None
                value_60 = local_t2p_l6266_e2b8a06d0c_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l6267_3b5669b2c8_1.get()
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_63, value_65)
                _stmt_stack[-1].append(value_66)
                if value_55 is not None:
                    raise value_55
                value_56._cell(1).value = _storage._store_722c8d56560652(value_56._cell(1).value, value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l6266_e2b8a06d0c_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l6266_e2b8a06d0c_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l6270_83671160af_17
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_72, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l6271_d6e4e84a2d_48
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
                value_80 = local_t2p_l6271_d6e4e84a2d_48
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
                        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_84)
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
def fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, local_t2p_l6272_ce33e9f4a4_0, local_t2p_l6273_e01824b09a_1, local_t2p_l6274_4e3d9818c4_2, local_t2p_l6275_96457dde06_3):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac"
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
    with state._heap.frame(state, (local_t2p_l6272_ce33e9f4a4_0, local_t2p_l6273_e01824b09a_1, local_t2p_l6274_4e3d9818c4_2, local_t2p_l6275_96457dde06_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6273_e01824b09a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l6273_e01824b09a_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                    value_11 = value_10 == 1
                    value_8 = value_11
                if value_8:
                    value_13 = local_t2p_l6272_ce33e9f4a4_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_12 = value_16
                else:
                    value_17 = local_t2p_l6273_e01824b09a_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_12 = value_18
                local_t2p_l6276_db9f6b9162_18 = value_12
                _roots.scopes[-1].append(local_t2p_l6276_db9f6b9162_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l6272_ce33e9f4a4_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6276_db9f6b9162_18
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_931182ba3a(state, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l6277_b41d8f5eda_25 = value_25
                _roots.scopes[-1].append(local_t2p_l6277_b41d8f5eda_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l6275_96457dde06_3.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_27, value_29)
                local_t2p_l6278_897d098ed9_30 = value_30
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l6274_4e3d9818c4_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l6275_96457dde06_3.get()
                value_35 = value_34 == "dispatchEvent"
                if value_35:
                    value_36 = 1.0
                else:
                    value_36 = 2.0
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l6278_897d098ed9_30
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_33, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l6275_96457dde06_3.get()
                value_42 = value_41 == "dispatchEvent"
                if value_42:
                    with _roots.heap.scope_context:
                        try:
                            value_43 = local_t2p_l6274_4e3d9818c4_2.get()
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
                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                            local_t2p_l6279_eeee04fa30_48 = value_48
                            _roots.scopes[-1].append(local_t2p_l6279_eeee04fa30_48)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l6279_eeee04fa30_48
                            value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                            value_52 = value_51 == 7
                            value_53 = value_52
                            if value_52:
                                value_54 = local_t2p_l6272_ce33e9f4a4_0.get()
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l6279_eeee04fa30_48
                                if value_57.tag != 7:
                                    raise PortableFault(1, None)
                                value_58 = value_57._read(0)
                                _stmt_stack[-1].append(value_58)
                                if not isinstance(value_56, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_56.check(state._heap, value_58, 1, "t2p: invalid weak-table handle")
                                value_59 = id(value_58) in value_56.entries
                                value_53 = value_59
                            local_t2p_l6280_e230f6eb28_59 = value_53
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_61 = local_t2p_l6280_e230f6eb28_59
                            value_62 = not (value_61)
                            if value_62:
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l6278_897d098ed9_30
                                    value_64 = value_63 + "parameter 1 is not of type 'Event'."
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    raise _Return(value_66)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_67 = local_t2p_l6272_ce33e9f4a4_0.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l6274_4e3d9818c4_2.get()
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
                            value_74 = _storage._copy_722c8d56560652(value_73, False)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_68, value_75)
                            _stmt_stack[-1].append(value_76)
                            local_t2p_l6281_8fe8bfd3fc_76 = value_76
                            _roots.scopes[-1].append(local_t2p_l6281_8fe8bfd3fc_76)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_78 = local_t2p_l6281_8fe8bfd3fc_76
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = (value_79._fields[12].get() if value_79._addressed & (1 << 12) else value_79._fields[12])
                            if value_80:
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l6272_ce33e9f4a4_0.get()
                                    _stmt_stack[-1].append(value_81)
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("InvalidStateError")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l6278_897d098ed9_30
                                    value_87 = value_86 + "The event is already being dispatched."
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_84, value_85, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    raise _Thrown("_exception_722c8d56560652", value_89, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_90 = None
                            try:
                                value_92 = local_t2p_l6281_8fe8bfd3fc_76
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                value_91 = value_93
                            except PortableFault as value_94:
                                value_90 = value_94
                                value_91 = None
                            if value_90 is not None:
                                raise value_90
                            value_91._cell(8).value = False
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l6277_b41d8f5eda_25
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                            _stmt_stack[-1].append(value_97)
                            value_98 = _storage._read_tag_722c8d56560652(value_97, _roots.operands[-1])
                            value_99 = value_98 == 7
                            value_100 = value_99
                            if value_99:
                                value_101 = local_t2p_l6277_b41d8f5eda_25
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                _stmt_stack[-1].append(value_103)
                                if value_103.tag != 7:
                                    raise PortableFault(1, None)
                                value_104 = value_103._read(0)
                                _stmt_stack[-1].append(value_104)
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = (value_105._fields[6].get() if value_105._addressed & (1 << 6) else value_105._fields[6])
                                _stmt_stack[-1].append(value_106)
                                value_107 = _storage._read_tag_bd2038ed2e069f(value_106, _roots.operands[-1])
                                value_108 = value_107 == 37
                                value_100 = value_108
                            if value_100:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_109 = local_t2p_l6272_ce33e9f4a4_0.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l6277_b41d8f5eda_25
                                        if value_111 is None:
                                            raise PortableFault(1, None)
                                        value_112 = value_111.get()
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _storage._copy_722c8d56560652(value_113, False)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell(value_114)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = local_t2p_l6281_8fe8bfd3fc_76
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = fn_t2p_rt_browser_events_ts_treePath_4127___337fa4d0e4(state, value_110, value_115, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        local_t2p_l6282_ca34643374_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l6282_ca34643374_118)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_120 = local_t2p_l6272_ce33e9f4a4_0.get()
                                        _stmt_stack[-1].append(value_120)
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_121 = value_120.get()
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = (value_121._fields[6].get() if value_121._addressed & (1 << 6) else value_121._fields[6])
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = local_t2p_l6281_8fe8bfd3fc_76
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l6282_ca34643374_118
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        def value_127(capture0, capture1):
                                            def invoke():
                                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, capture0, capture1)
                                            def clone():
                                                value_128 = capture0.get()
                                                value_129 = _Cell(value_128)
                                                value_130 = capture1.get()
                                                value_131 = _Cell(value_130)
                                                return value_127(value_129, value_131)
                                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed), (state, capture0, capture1,))
                                        value_132 = _roots.keep(value_127(value_124, value_126))
                                        if value_122 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_122.invoke(value_132)
                                        _stmt_stack[-1].append(value_133)
                                        raise _Return(value_133)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            value_134 = local_t2p_l6272_ce33e9f4a4_0.get()
                            _stmt_stack[-1].append(value_134)
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            _stmt_stack[-1].append(value_135)
                            value_136 = (value_135._fields[6].get() if value_135._addressed & (1 << 6) else value_135._fields[6])
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l6277_b41d8f5eda_25
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = local_t2p_l6281_8fe8bfd3fc_76
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            def value_141(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, capture0, capture1)
                                def clone():
                                    value_142 = capture0.get()
                                    value_143 = _Cell(value_142)
                                    value_144 = capture1.get()
                                    value_145 = _Cell(value_144)
                                    return value_141(value_143, value_145)
                                return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d), (state, capture0, capture1,))
                            value_146 = _roots.keep(value_141(value_138, value_140))
                            if value_136 is None:
                                raise PortableFault(1, None)
                            value_147 = value_136.invoke(value_146)
                            _stmt_stack[-1].append(value_147)
                            raise _Return(value_147)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_148 = local_t2p_l6274_4e3d9818c4_2.get()
                _stmt_stack[-1].append(value_148)
                if value_148 is None:
                    raise PortableFault(1, None)
                value_149 = value_148.get()
                _stmt_stack[-1].append(value_149)
                value_150 = 0.0
                if math.isnan(value_150):
                    value_150 = 0
                elif math.isinf(value_150):
                    value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                else:
                    value_150 = int(value_150)
                value_151 = int(value_150) & ((1 << 64) - 1)
                if value_151 < 0 or value_151 >= len(value_149.cells):
                    raise PortableFault(1, None)
                value_152 = value_149.cells[value_151].get()
                _stmt_stack[-1].append(value_152)
                value_153 = _storage._copy_722c8d56560652(value_152, False)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l6278_897d098ed9_30
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_154, value_156)
                local_t2p_l6283_4de626f69c_157 = value_157
            except (_Return, _Thrown) as _stmt_error:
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
                value_159 = local_t2p_l6274_4e3d9818c4_2.get()
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159.get()
                value_161 = 1.0
                if math.isnan(value_161):
                    value_161 = 0
                elif math.isinf(value_161):
                    value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                else:
                    value_161 = int(value_161)
                value_162 = int(value_161) & ((1 << 64) - 1)
                if value_162 < 0 or value_162 >= len(value_160.cells):
                    raise PortableFault(1, None)
                value_163 = value_160.cells[value_162].get()
                value_164 = _storage._copy_722c8d56560652(value_163, False)
                local_t2p_l6284_854b227eef_164 = value_164
                _roots.scopes[-1].append(local_t2p_l6284_854b227eef_164)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = local_t2p_l6274_4e3d9818c4_2.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(2.0)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_167, value_168)
                _stmt_stack[-1].append(value_169)
                local_t2p_l6285_d94e8ba894_169 = value_169
                _roots.scopes[-1].append(local_t2p_l6285_d94e8ba894_169)
            except (_Return, _Thrown) as _stmt_error:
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
                value_171 = local_t2p_l6284_854b227eef_164
                value_172 = _storage._read_tag_722c8d56560652(value_171, _roots.operands[-1])
                value_173 = value_172 != 7
                value_174 = value_173
                if value_173:
                    value_175 = local_t2p_l6284_854b227eef_164
                    value_176 = _storage._read_tag_722c8d56560652(value_175, _roots.operands[-1])
                    value_177 = value_176 != 1
                    value_174 = value_177
                value_178 = value_174
                if value_174:
                    value_179 = local_t2p_l6284_854b227eef_164
                    value_180 = _storage._read_tag_722c8d56560652(value_179, _roots.operands[-1])
                    value_181 = value_180 != 0
                    value_178 = value_181
                if value_178:
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l6278_897d098ed9_30
                        value_183 = value_182 + "parameter 2 is not of type 'Object'."
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_184)
                        _stmt_stack[-1].append(value_185)
                        raise _Return(value_185)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l6286_51ba1f6bdd_185 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6287_d438ed0ec5_186 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6288_01495e9663_187 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6289_04892ac0ba_188 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l6290_f32b233d85_189 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_191)
                local_t2p_l6291_139f745d81_191 = _roots.bind(_Cell(value_191))
            except (_Return, _Thrown) as _stmt_error:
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
                value_193 = local_t2p_l6285_d94e8ba894_169
                value_194 = _storage._read_tag_722c8d56560652(value_193, _roots.operands[-1])
                value_195 = value_194 == 7
                if value_195:
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l6285_d94e8ba894_169
                        value_197 = _storage._copy_722c8d56560652(value_196, False)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("capture")
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_201)
                        local_t2p_l6286_51ba1f6bdd_185 = value_202
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = local_t2p_l6275_96457dde06_3.get()
                        value_204 = value_203 == "addEventListener"
                        if value_204:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_205 = local_t2p_l6285_d94e8ba894_169
                                    value_206 = _storage._copy_722c8d56560652(value_205, False)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell("once")
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_207, value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_210)
                                    local_t2p_l6287_d438ed0ec5_186 = value_211
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_212 = local_t2p_l6285_d94e8ba894_169
                                    value_213 = _storage._copy_722c8d56560652(value_212, False)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell("passive")
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_214, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    local_t2p_l6292_6715c85d68_216 = value_216
                                    _roots.scopes[-1].append(local_t2p_l6292_6715c85d68_216)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_218 = local_t2p_l6292_6715c85d68_216
                                    value_219 = _storage._copy_722c8d56560652(value_218, False)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_220)
                                    local_t2p_l6288_01495e9663_187 = value_221
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_222 = local_t2p_l6292_6715c85d68_216
                                    value_223 = _storage._read_tag_722c8d56560652(value_222, None)
                                    value_224 = value_223 != 0
                                    local_t2p_l6289_04892ac0ba_188 = value_224
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_225 = local_t2p_l6285_d94e8ba894_169
                                    value_226 = _storage._copy_722c8d56560652(value_225, False)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell("signal")
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_227, value_228)
                                    _stmt_stack[-1].append(value_229)
                                    local_t2p_l6291_139f745d81_191.value = _storage._store_722c8d56560652(local_t2p_l6291_139f745d81_191.value, value_229)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_230 = local_t2p_l6291_139f745d81_191.get()
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _storage._read_tag_722c8d56560652(value_230, _roots.operands[-1])
                                    value_232 = value_231 != 0
                                    if value_232:
                                        def value_233():
                                            nonlocal local_t2p_l6278_897d098ed9_30, local_t2p_l6283_4de626f69c_157, local_t2p_l6286_51ba1f6bdd_185, local_t2p_l6287_d438ed0ec5_186, local_t2p_l6288_01495e9663_187, local_t2p_l6289_04892ac0ba_188, local_t2p_l6290_f32b233d85_189
                                            with _roots.heap.statement_context:
                                                value_234 = local_t2p_l6272_ce33e9f4a4_0.get()
                                                _stmt_stack[-1].append(value_234)
                                                if value_234 is None:
                                                    raise PortableFault(1, None)
                                                value_235 = value_234.get()
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = (value_235._fields[7].get() if value_235._addressed & (1 << 7) else value_235._fields[7])
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = local_t2p_l6291_139f745d81_191.get()
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = _storage._copy_722c8d56560652(value_237, False)
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = local_t2p_l6278_897d098ed9_30
                                                if value_236 is None:
                                                    raise PortableFault(1, None)
                                                value_240 = value_236.invoke(value_238, value_239)
                                                local_t2p_l6290_f32b233d85_189 = value_240
                                        value_233()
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
                        value_241 = local_t2p_l6285_d94e8ba894_169
                        value_242 = _storage._copy_722c8d56560652(value_241, False)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_243)
                        local_t2p_l6286_51ba1f6bdd_185 = value_244
                    except (_Return, _Thrown) as _stmt_error:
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
                value_245 = local_t2p_l6284_854b227eef_164
                value_246 = _storage._read_tag_722c8d56560652(value_245, _roots.operands[-1])
                value_247 = value_246 == 1
                value_248 = value_247
                if not value_247:
                    value_249 = local_t2p_l6284_854b227eef_164
                    value_250 = _storage._read_tag_722c8d56560652(value_249, _roots.operands[-1])
                    value_251 = value_250 == 0
                    value_248 = value_251
                if value_248:
                    _stmt_stack.append([])
                    try:
                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_252)
                        raise _Return(value_252)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_253 = local_t2p_l6290_f32b233d85_189
                if value_253:
                    _stmt_stack.append([])
                    try:
                        value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_254)
                        raise _Return(value_254)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_255 = local_t2p_l6275_96457dde06_3.get()
                value_256 = value_255 == "addEventListener"
                value_257 = value_256
                if value_256:
                    value_258 = local_t2p_l6289_04892ac0ba_188
                    value_259 = not (value_258)
                    value_257 = value_259
                value_260 = value_257
                if value_257:
                    value_261 = local_t2p_l6272_ce33e9f4a4_0.get()
                    _stmt_stack[-1].append(value_261)
                    value_262 = _Cell(value_261)
                    _stmt_stack[-1].append(value_262)
                    value_263 = local_t2p_l6277_b41d8f5eda_25
                    if value_263 is None:
                        raise PortableFault(1, None)
                    value_264 = value_263.get()
                    _stmt_stack[-1].append(value_264)
                    value_265 = (value_264._fields[1].get() if value_264._addressed & (1 << 1) else value_264._fields[1])
                    _stmt_stack[-1].append(value_265)
                    value_266 = _storage._copy_722c8d56560652(value_265, False)
                    _stmt_stack[-1].append(value_266)
                    value_267 = _Cell(value_266)
                    _stmt_stack[-1].append(value_267)
                    value_268 = fn_t2p_rt_browser_events_ts_passiveRoot_461_501cb24f17(state, value_262, value_267)
                    value_260 = value_268
                value_269 = value_260
                if value_260:
                    value_270 = local_t2p_l6283_4de626f69c_157
                    value_271 = value_270 == "wheel"
                    value_272 = value_271
                    if not value_271:
                        value_273 = local_t2p_l6283_4de626f69c_157
                        value_274 = value_273 == "mousewheel"
                        value_272 = value_274
                    value_275 = value_272
                    if not value_272:
                        value_276 = local_t2p_l6283_4de626f69c_157
                        value_277 = value_276 == "touchstart"
                        value_275 = value_277
                    value_278 = value_275
                    if not value_275:
                        value_279 = local_t2p_l6283_4de626f69c_157
                        value_280 = value_279 == "touchmove"
                        value_278 = value_280
                    value_269 = value_278
                if value_269:
                    try:
                        local_t2p_l6288_01495e9663_187 = True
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
                value_281 = local_t2p_l6275_96457dde06_3.get()
                value_282 = value_281 == "addEventListener"
                if value_282:
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l6291_139f745d81_191.get()
                        _stmt_stack[-1].append(value_283)
                        value_284 = _storage._read_tag_722c8d56560652(value_283, _roots.operands[-1])
                        value_285 = value_284 == 0
                        if value_285:
                            _stmt_stack.append([])
                            try:
                                value_286 = local_t2p_l6277_b41d8f5eda_25
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = local_t2p_l6283_4de626f69c_157
                                value_289 = _Cell(value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = local_t2p_l6284_854b227eef_164
                                value_291 = _storage._copy_722c8d56560652(value_290, False)
                                _stmt_stack[-1].append(value_291)
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = local_t2p_l6286_51ba1f6bdd_185
                                value_294 = _Cell(value_293)
                                _stmt_stack[-1].append(value_294)
                                value_295 = local_t2p_l6287_d438ed0ec5_186
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = local_t2p_l6288_01495e9663_187
                                value_298 = _Cell(value_297)
                                _stmt_stack[-1].append(value_298)
                                value_299 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_287, value_289, value_292, value_294, value_296, value_298)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_300 = local_t2p_l6272_ce33e9f4a4_0.get()
                                _stmt_stack[-1].append(value_300)
                                if value_300 is None:
                                    raise PortableFault(1, None)
                                value_301 = value_300.get()
                                _stmt_stack[-1].append(value_301)
                                value_302 = (value_301._fields[8].get() if value_301._addressed & (1 << 8) else value_301._fields[8])
                                _stmt_stack[-1].append(value_302)
                                value_303 = local_t2p_l6291_139f745d81_191.get()
                                _stmt_stack[-1].append(value_303)
                                value_304 = _storage._copy_722c8d56560652(value_303, False)
                                _stmt_stack[-1].append(value_304)
                                value_305 = local_t2p_l6277_b41d8f5eda_25
                                value_306 = local_t2p_l6283_4de626f69c_157
                                value_307 = local_t2p_l6284_854b227eef_164
                                value_308 = _storage._copy_722c8d56560652(value_307, False)
                                _stmt_stack[-1].append(value_308)
                                value_309 = local_t2p_l6286_51ba1f6bdd_185
                                value_310 = local_t2p_l6287_d438ed0ec5_186
                                value_311 = local_t2p_l6288_01495e9663_187
                                if value_302 is None:
                                    raise PortableFault(1, None)
                                value_312 = value_302.invoke(value_304, value_305, value_306, value_308, value_309, value_310, value_311)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_313 = local_t2p_l6277_b41d8f5eda_25
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l6283_4de626f69c_157
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l6284_854b227eef_164
                        value_318 = _storage._copy_722c8d56560652(value_317, False)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = local_t2p_l6286_51ba1f6bdd_185
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_314, value_316, value_319, value_321)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_323 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_323)
                raise _Return(value_323)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c(state, local_t2p_l6293_03afce3ee5_0, local_t2p_l6294_138ff861ce_1, local_t2p_l6295_f19bc6184d_2):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_5c4846973c"
    with state._heap.frame(state, (local_t2p_l6293_03afce3ee5_0, local_t2p_l6294_138ff861ce_1, local_t2p_l6295_f19bc6184d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6293_03afce3ee5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6294_138ff861ce_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6295_f19bc6184d_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, _Cell(argument0))
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, value_5, value_8, value_10, value_13)
                _stmt_stack[-1].append(value_14)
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

_linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = False
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85(state, local_t2p_l6296_4b21e88361_0, local_t2p_l6297_46b0f957a3_1, local_t2p_l6298_a5fed31144_2, local_t2p_l6299_5a566a98c9_3):
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_b4c5d40f85 = True
    with state._heap.frame(state, (local_t2p_l6296_4b21e88361_0, local_t2p_l6297_46b0f957a3_1, local_t2p_l6298_a5fed31144_2, local_t2p_l6299_5a566a98c9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l6296_4b21e88361_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l6297_46b0f957a3_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l6298_a5fed31144_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l6299_5a566a98c9_3.get()
                        _stmt_stack[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l6300_ddaf82ab3c_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l6300_ddaf82ab3c_10)
                            value_13 = value_12
                        value_14 = _roots.keep(_WeakMap(state._heap))
                        def value_15():
                            def invoke(argument0):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122), (state, ))
                        value_16 = _roots.keep(value_15())
                        def value_17():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_17()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98), (state, ))
                        value_18 = _roots.keep(value_17())
                        def value_19():
                            def invoke(argument0, argument1, argument2, argument3, argument4, argument5, argument6):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                            def clone():
                                return value_19()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3), (state, ))
                        value_20 = _roots.keep(value_19())
                        value_21 = _roots.keep(Type_t2p_rt_browser_events_ts_JsBrowserEvents_740f7367bc(value_9, value_5, value_7, value_13, value_14, value_8, value_16, value_18, value_20))
                        local_t2p_l6301_baf9c6ab79_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l6301_baf9c6ab79_21)
                    value_24 = value_23
                local_t2p_l6302_ae1f1e7b35_24 = value_24
                _roots.scopes[-1].append(local_t2p_l6302_ae1f1e7b35_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l6302_ae1f1e7b35_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l6297_46b0f957a3_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_27, value_30)
                _stmt_stack[-1].append(value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l6296_4b21e88361_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l6303_b0f01247aa_36 = value_36
                _roots.scopes[-1].append(local_t2p_l6303_b0f01247aa_36)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = _Cell("addEventListener")
                        value_39 = _Cell("removeEventListener")
                        value_40 = _Cell("dispatchEvent")
                        value_41 = _Vector([value_38, value_39, value_40], 3)
                        local_t2p_l6304_bd685ecbe9_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l6304_bd685ecbe9_41)
                    value_44 = value_43
                local_t2p_l6305_d92733d6ae_44 = value_44
                _roots.scopes[-1].append(local_t2p_l6305_d92733d6ae_44)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6306_73d10854c7_45 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_47 = local_t2p_l6306_73d10854c7_45
                            value_48 = local_t2p_l6305_d92733d6ae_44
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = len(value_49.cells)
                            value_51 = int(value_50) & ((1 << 64) - 1)
                            value_52 = float(value_51)
                            value_53 = value_47 < value_52
                            value_54 = value_53
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_54:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_55 = local_t2p_l6305_d92733d6ae_44
                                    if value_55 is None:
                                        raise PortableFault(1, None)
                                    value_56 = value_55.get()
                                    value_57 = local_t2p_l6306_73d10854c7_45
                                    value_58 = value_57
                                    if math.isnan(value_58):
                                        value_58 = 0
                                    elif math.isinf(value_58):
                                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                    else:
                                        value_58 = int(value_58)
                                    value_59 = int(value_58) & ((1 << 64) - 1)
                                    if value_59 < 0 or value_59 >= len(value_56.cells):
                                        raise PortableFault(1, None)
                                    value_60 = value_56.cells[value_59].get()
                                    local_t2p_l6307_c0bfb22280_60 = value_60
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l6303_b0f01247aa_36
                                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("EventTarget.prototype")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l6307_c0bfb22280_60
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("value")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l6302_ae1f1e7b35_24
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l6307_c0bfb22280_60
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    def value_73(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_74 = capture0.get()
                                            value_75 = _Cell(value_74)
                                            value_76 = capture1.get()
                                            value_77 = _Cell(value_76)
                                            return value_73(value_75, value_77)
                                        return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de), (state, capture0, capture1,))
                                    value_78 = _roots.keep(value_73(value_70, value_72))
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_64, value_65, value_67, value_68, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    local_t2p_l6308_c86a77679f_80 = _roots.bind(_Cell(value_80))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_82 = local_t2p_l6297_46b0f957a3_1.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _storage._read_tag_722c8d56560652(value_82, _roots.operands[-1])
                                    value_84 = value_83 == 7
                                    if value_84:
                                        def value_85():
                                            nonlocal local_t2p_l6306_73d10854c7_45, local_t2p_l6307_c0bfb22280_60
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l6309_01415672e3_85 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_87 = local_t2p_l6309_01415672e3_85
                                                            value_88 = local_t2p_l6297_46b0f957a3_1.get()
                                                            if value_88.tag != 7:
                                                                raise PortableFault(1, None)
                                                            value_89 = value_88._read(0)
                                                            if value_89 is None:
                                                                raise PortableFault(1, None)
                                                            value_90 = value_89.get()
                                                            value_91 = (value_90._fields[3].get() if value_90._addressed & (1 << 3) else value_90._fields[3])
                                                            if value_91 is None:
                                                                raise PortableFault(1, None)
                                                            value_92 = value_91.get()
                                                            value_93 = len(value_92.cells)
                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                            value_95 = float(value_94)
                                                            value_96 = value_87 < value_95
                                                            value_97 = value_96
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_97:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_98 = local_t2p_l6297_46b0f957a3_1.get()
                                                                    if value_98.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_99 = value_98._read(0)
                                                                    if value_99 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_100 = value_99.get()
                                                                    value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
                                                                    if value_101 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_102 = value_101.get()
                                                                    value_103 = local_t2p_l6309_01415672e3_85
                                                                    value_104 = value_103
                                                                    if math.isnan(value_104):
                                                                        value_104 = 0
                                                                    elif math.isinf(value_104):
                                                                        value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                                                    else:
                                                                        value_104 = int(value_104)
                                                                    value_105 = int(value_104) & ((1 << 64) - 1)
                                                                    if value_105 < 0 or value_105 >= len(value_102.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_102.cells[value_105].get()
                                                                    local_t2p_l6310_21487db765_106 = value_106
                                                                    _roots.scopes[-1].append(local_t2p_l6310_21487db765_106)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_108 = local_t2p_l6310_21487db765_106
                                                                    if value_108 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_109 = value_108.get()
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                                                    _stmt_stack[-1].append(value_110)
                                                                    value_111 = _storage._read_tag_722c8d56560652(value_110, _roots.operands[-1])
                                                                    value_112 = value_111 == 4
                                                                    value_113 = value_112
                                                                    if value_112:
                                                                        value_114 = local_t2p_l6310_21487db765_106
                                                                        if value_114 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_115 = value_114.get()
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = (value_115._fields[0].get() if value_115._addressed & (1 << 0) else value_115._fields[0])
                                                                        _stmt_stack[-1].append(value_116)
                                                                        if value_116.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_117 = value_116._read(0)
                                                                        value_118 = local_t2p_l6307_c0bfb22280_60
                                                                        value_119 = value_117 == value_118
                                                                        value_113 = value_119
                                                                    if value_113:
                                                                        try:
                                                                            value_120 = None
                                                                            try:
                                                                                value_122 = local_t2p_l6310_21487db765_106
                                                                                if value_122 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_123 = value_122.get()
                                                                                value_121 = value_123
                                                                            except PortableFault as value_124:
                                                                                value_120 = value_124
                                                                                value_121 = None
                                                                            value_125 = local_t2p_l6308_c86a77679f_80.get()
                                                                            value_126 = _storage._copy_722c8d56560652(value_125, False)
                                                                            if value_120 is not None:
                                                                                raise value_120
                                                                            value_121._cell(1).value = _storage._store_722c8d56560652(value_121._cell(1).value, value_126)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_127 = None
                                                                            try:
                                                                                value_129 = local_t2p_l6310_21487db765_106
                                                                                if value_129 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_130 = value_129.get()
                                                                                value_128 = value_130
                                                                            except PortableFault as value_131:
                                                                                value_127 = value_131
                                                                                value_128 = None
                                                                            if value_127 is not None:
                                                                                raise value_127
                                                                            value_128._cell(8).value = ""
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
                                                                value_132 = local_t2p_l6309_01415672e3_85
                                                                value_133 = value_132 + 1.0
                                                                local_t2p_l6309_01415672e3_85 = value_133
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_85()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_134 = local_t2p_l6306_73d10854c7_45
                                value_135 = value_134 + 1.0
                                local_t2p_l6306_73d10854c7_45 = value_135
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
                value_136 = local_t2p_l6296_4b21e88361_0.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(False)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_137, value_138, value_139)
                _stmt_stack[-1].append(value_140)
                local_t2p_l6311_ade531ba0e_140 = value_140
                _roots.scopes[-1].append(local_t2p_l6311_ade531ba0e_140)
            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = _Cell("EventTarget")
                _stmt_stack[-1].append(value_142)
                value_143 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_142)
                _stmt_stack[-1].append(value_143)
                local_t2p_l6312_9ff28a79b6_143 = value_143
                _roots.scopes[-1].append(local_t2p_l6312_9ff28a79b6_143)
            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = local_t2p_l6311_ade531ba0e_140
                value_146 = _storage._read_tag_722c8d56560652(value_145, _roots.operands[-1])
                value_147 = value_146 == 7
                if value_147:
                    _stmt_stack.append([])
                    try:
                        value_148 = None
                        try:
                            value_150 = local_t2p_l6311_ade531ba0e_140
                            if value_150.tag != 7:
                                raise PortableFault(1, None)
                            value_151 = value_150._read(0)
                            _stmt_stack[-1].append(value_151)
                            if value_151 is None:
                                raise PortableFault(1, None)
                            value_152 = value_151.get()
                            _stmt_stack[-1].append(value_152)
                            value_149 = value_152
                        except PortableFault as value_153:
                            value_148 = value_153
                            value_149 = None
                        value_154 = "EventTarget"
                        def value_155():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_155()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976), (state, ))
                        value_156 = _roots.keep(value_155())
                        value_157 = value_156
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l6302_ae1f1e7b35_24
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        def value_160(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                return value_160(value_162)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31), (state, capture0,))
                        value_163 = _roots.keep(value_160(value_159))
                        value_164 = value_163
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l6312_9ff28a79b6_143
                        if value_165 is None:
                            raise PortableFault(1, None)
                        value_166 = value_165.get()
                        _stmt_stack[-1].append(value_166)
                        value_167 = (value_166._fields[2].get() if value_166._addressed & (1 << 2) else value_166._fields[2])
                        value_168 = value_167
                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_154, value_157, value_164, value_168,))
                        _stmt_stack[-1].append(value_169)
                        if value_148 is not None:
                            raise value_148
                        value_149._cell(6).value = _storage._store_bd2038ed2e069f(value_149._cell(6).value, value_169)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_170 = local_t2p_l6296_4b21e88361_0.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("Event")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(True)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_171, value_172, value_173)
                _stmt_stack[-1].append(value_174)
                local_t2p_l6313_9b80c275bd_174 = value_174
                _roots.scopes[-1].append(local_t2p_l6313_9b80c275bd_174)
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l6296_4b21e88361_0.get()
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("Event")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(False)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_177, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                local_t2p_l6314_695528ca90_180 = value_180
                _roots.scopes[-1].append(local_t2p_l6314_695528ca90_180)
            except (_Return, _Thrown) as _stmt_error:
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
                value_182 = _Cell("Event")
                _stmt_stack[-1].append(value_182)
                value_183 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_182)
                _stmt_stack[-1].append(value_183)
                local_t2p_l6315_b21c4b366b_183 = value_183
                _roots.scopes[-1].append(local_t2p_l6315_b21c4b366b_183)
            except (_Return, _Thrown) as _stmt_error:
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
                value_185 = local_t2p_l6314_695528ca90_180
                value_186 = _storage._read_tag_722c8d56560652(value_185, _roots.operands[-1])
                value_187 = value_186 == 7
                if value_187:
                    _stmt_stack.append([])
                    try:
                        value_188 = None
                        try:
                            value_190 = local_t2p_l6314_695528ca90_180
                            if value_190.tag != 7:
                                raise PortableFault(1, None)
                            value_191 = value_190._read(0)
                            _stmt_stack[-1].append(value_191)
                            if value_191 is None:
                                raise PortableFault(1, None)
                            value_192 = value_191.get()
                            _stmt_stack[-1].append(value_192)
                            value_189 = value_192
                        except PortableFault as value_193:
                            value_188 = value_193
                            value_189 = None
                        value_194 = "Event"
                        def value_195():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_195()
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6), (state, ))
                        value_196 = _roots.keep(value_195())
                        value_197 = value_196
                        _stmt_stack[-1].append(value_197)
                        value_198 = local_t2p_l6302_ae1f1e7b35_24
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        def value_200(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_201 = capture0.get()
                                value_202 = _Cell(value_201)
                                return value_200(value_202)
                            return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3), (state, capture0,))
                        value_203 = _roots.keep(value_200(value_199))
                        value_204 = value_203
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l6315_b21c4b366b_183
                        if value_205 is None:
                            raise PortableFault(1, None)
                        value_206 = value_205.get()
                        _stmt_stack[-1].append(value_206)
                        value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                        value_208 = value_207
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_194, value_197, value_204, value_208,))
                        _stmt_stack[-1].append(value_209)
                        if value_188 is not None:
                            raise value_188
                        value_189._cell(6).value = _storage._store_bd2038ed2e069f(value_189._cell(6).value, value_209)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_210 = local_t2p_l6296_4b21e88361_0.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("SubmitEvent")
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(True)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_211, value_212, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("SubmitEvent.prototype")
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("submitter")
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell("get")
                _stmt_stack[-1].append(value_218)
                value_219 = local_t2p_l6302_ae1f1e7b35_24
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                def value_221(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_222 = capture0.get()
                        value_223 = _Cell(value_222)
                        return value_221(value_223)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9), (state, capture0,))
                value_224 = _roots.keep(value_221(value_220))
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_215, value_216, value_217, value_218, value_225)
                _stmt_stack[-1].append(value_226)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_227 = [_Cell(item) for item in ("type", "target", "srcElement", "currentTarget", "eventPhase", "bubbles", "cancelable", "composed", "defaultPrevented", "cancelBubble", "returnValue",)]
                        value_228 = _Vector(value_227, 11)
                        local_t2p_l6316_5761df2bf8_228 = _roots.bind(_Cell(value_228))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_230 = _roots.keep(local_t2p_l6316_5761df2bf8_228)
                    value_231 = value_230
                local_t2p_l6317_02b9ea91f2_231 = value_231
                _roots.scopes[-1].append(local_t2p_l6317_02b9ea91f2_231)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6318_7285ab0bea_232 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_234 = local_t2p_l6318_7285ab0bea_232
                            value_235 = local_t2p_l6317_02b9ea91f2_231
                            if value_235 is None:
                                raise PortableFault(1, None)
                            value_236 = value_235.get()
                            value_237 = len(value_236.cells)
                            value_238 = int(value_237) & ((1 << 64) - 1)
                            value_239 = float(value_238)
                            value_240 = value_234 < value_239
                            value_241 = value_240
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_241:
                            break
                        try:
                            try:
                                value_242 = local_t2p_l6317_02b9ea91f2_231
                                if value_242 is None:
                                    raise PortableFault(1, None)
                                value_243 = value_242.get()
                                value_244 = local_t2p_l6318_7285ab0bea_232
                                value_245 = value_244
                                if math.isnan(value_245):
                                    value_245 = 0
                                elif math.isinf(value_245):
                                    value_245 = ((1 << 64) - 1) if value_245 > 0 else 0
                                else:
                                    value_245 = int(value_245)
                                value_246 = int(value_245) & ((1 << 64) - 1)
                                if value_246 < 0 or value_246 >= len(value_243.cells):
                                    raise PortableFault(1, None)
                                value_247 = value_243.cells[value_246].get()
                                local_t2p_l6319_9160024483_247 = value_247
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_249 = local_t2p_l6313_9b80c275bd_174
                                value_250 = _storage._copy_722c8d56560652(value_249, False)
                                _stmt_stack[-1].append(value_250)
                                value_251 = _Cell(value_250)
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell("Event.prototype")
                                _stmt_stack[-1].append(value_252)
                                value_253 = local_t2p_l6319_9160024483_247
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = _Cell("get")
                                _stmt_stack[-1].append(value_255)
                                value_256 = local_t2p_l6302_ae1f1e7b35_24
                                value_257 = _Cell(value_256)
                                _stmt_stack[-1].append(value_257)
                                value_258 = local_t2p_l6319_9160024483_247
                                value_259 = _Cell(value_258)
                                _stmt_stack[-1].append(value_259)
                                def value_260(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_261 = capture0.get()
                                        value_262 = _Cell(value_261)
                                        value_263 = capture1.get()
                                        value_264 = _Cell(value_263)
                                        return value_260(value_262, value_264)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff), (state, capture0, capture1,))
                                value_265 = _roots.keep(value_260(value_257, value_259))
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_251, value_252, value_254, value_255, value_266)
                                _stmt_stack[-1].append(value_267)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_268 = local_t2p_l6318_7285ab0bea_232
                                value_269 = value_268 + 1.0
                                local_t2p_l6318_7285ab0bea_232 = value_269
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
                    local_t2p_l6320_ef0e1b5193_269 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_271 = local_t2p_l6320_ef0e1b5193_269
                            value_272 = value_271 < 2.0
                            value_273 = value_272
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_273:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_274 = local_t2p_l6320_ef0e1b5193_269
                                value_275 = value_274 == 0.0
                                if value_275:
                                    value_276 = "cancelBubble"
                                else:
                                    value_276 = "returnValue"
                                local_t2p_l6321_0a36f6874d_276 = value_276
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_278 = local_t2p_l6313_9b80c275bd_174
                                value_279 = _storage._copy_722c8d56560652(value_278, False)
                                _stmt_stack[-1].append(value_279)
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell("Event.prototype")
                                _stmt_stack[-1].append(value_281)
                                value_282 = local_t2p_l6321_0a36f6874d_276
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = _Cell("set")
                                _stmt_stack[-1].append(value_284)
                                value_285 = local_t2p_l6302_ae1f1e7b35_24
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = local_t2p_l6321_0a36f6874d_276
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                def value_289(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_290 = capture0.get()
                                        value_291 = _Cell(value_290)
                                        value_292 = capture1.get()
                                        value_293 = _Cell(value_292)
                                        return value_289(value_291, value_293)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d), (state, capture0, capture1,))
                                value_294 = _roots.keep(value_289(value_286, value_288))
                                value_295 = _Cell(value_294)
                                _stmt_stack[-1].append(value_295)
                                value_296 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_280, value_281, value_283, value_284, value_295)
                                _stmt_stack[-1].append(value_296)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_297 = local_t2p_l6320_ef0e1b5193_269
                                value_298 = value_297 + 1.0
                                local_t2p_l6320_ef0e1b5193_269 = value_298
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
                    local_t2p_l6322_7d9e8fd715_298 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_300 = local_t2p_l6322_7d9e8fd715_298
                            value_301 = value_300 < 3.0
                            value_302 = value_301
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_302:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_303 = local_t2p_l6322_7d9e8fd715_298
                                value_304 = value_303 == 0.0
                                if value_304:
                                    value_305 = "preventDefault"
                                else:
                                    value_306 = local_t2p_l6322_7d9e8fd715_298
                                    value_307 = value_306 == 1.0
                                    if value_307:
                                        value_308 = "stopPropagation"
                                    else:
                                        value_308 = "stopImmediatePropagation"
                                    value_305 = value_308
                                local_t2p_l6323_25c0f415bd_308 = value_305
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_310 = local_t2p_l6313_9b80c275bd_174
                                value_311 = _storage._copy_722c8d56560652(value_310, False)
                                _stmt_stack[-1].append(value_311)
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell("Event.prototype")
                                _stmt_stack[-1].append(value_313)
                                value_314 = local_t2p_l6323_25c0f415bd_308
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell("value")
                                _stmt_stack[-1].append(value_316)
                                value_317 = local_t2p_l6302_ae1f1e7b35_24
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = local_t2p_l6323_25c0f415bd_308
                                value_320 = _Cell(value_319)
                                _stmt_stack[-1].append(value_320)
                                def value_321(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_322 = capture0.get()
                                        value_323 = _Cell(value_322)
                                        value_324 = capture1.get()
                                        value_325 = _Cell(value_324)
                                        return value_321(value_323, value_325)
                                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9), (state, capture0, capture1,))
                                value_326 = _roots.keep(value_321(value_318, value_320))
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_312, value_313, value_315, value_316, value_327)
                                _stmt_stack[-1].append(value_328)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_329 = local_t2p_l6322_7d9e8fd715_298
                                value_330 = value_329 + 1.0
                                local_t2p_l6322_7d9e8fd715_298 = value_330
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
                value_331 = local_t2p_l6313_9b80c275bd_174
                value_332 = _storage._copy_722c8d56560652(value_331, False)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell("Event.prototype")
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell("timeStamp")
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell("get")
                _stmt_stack[-1].append(value_336)
                value_337 = local_t2p_l6302_ae1f1e7b35_24
                value_338 = _Cell(value_337)
                _stmt_stack[-1].append(value_338)
                def value_339(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_340 = capture0.get()
                        value_341 = _Cell(value_340)
                        return value_339(value_341)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865), (state, capture0,))
                value_342 = _roots.keep(value_339(value_338))
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_333, value_334, value_335, value_336, value_343)
                _stmt_stack[-1].append(value_344)
            except (_Return, _Thrown) as _stmt_error:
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
                value_345 = local_t2p_l6313_9b80c275bd_174
                value_346 = _storage._copy_722c8d56560652(value_345, False)
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell("Event.prototype")
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell("composedPath")
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell("value")
                _stmt_stack[-1].append(value_350)
                value_351 = local_t2p_l6302_ae1f1e7b35_24
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                def value_353(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_354 = capture0.get()
                        value_355 = _Cell(value_354)
                        return value_353(value_355)
                    return _Function(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, invoke, clone, state._function_code(fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da), (state, capture0,))
                value_356 = _roots.keep(value_353(value_352))
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_347, value_348, value_349, value_350, value_357)
                _stmt_stack[-1].append(value_358)
            except (_Return, _Thrown) as _stmt_error:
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
                value_359 = local_t2p_l6302_ae1f1e7b35_24
                _roots.operands[0].append(value_359)
                return value_359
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
def fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad(state, local_t2p_l6324_7a713fdc86_0) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad"
    global _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_events_ts_jsBrowserEvents_25f428aaad = True
    with state._heap.frame(state, (local_t2p_l6324_7a713fdc86_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6325_4b63c7fc54_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l6325_4b63c7fc54_1
                            value_4 = local_t2p_l6324_7a713fdc86_0.get()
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
                                value_13 = local_t2p_l6324_7a713fdc86_0.get()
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
                                value_17 = local_t2p_l6325_4b63c7fc54_1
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
                                value_23 = local_t2p_l6325_4b63c7fc54_1
                                value_24 = value_23 + 1.0
                                local_t2p_l6325_4b63c7fc54_1 = value_24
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
                    value_27 = local_t2p_l6324_7a713fdc86_0.get()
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
                        local_t2p_l6326_61a9cadf74_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l6326_61a9cadf74_30)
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
                    value_36 = local_t2p_l6324_7a713fdc86_0.get()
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c(state, local_t2p_l6327_f015cfef1e_0, local_t2p_l6328_6bbd4f0dfb_1, local_t2p_l6329_1bdaed7e24_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_3_5957a2b59c = True
    with state._heap.frame(state, (local_t2p_l6327_f015cfef1e_0, local_t2p_l6328_6bbd4f0dfb_1, local_t2p_l6329_1bdaed7e24_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6327_f015cfef1e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6328_6bbd4f0dfb_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[8].get() if value_10._addressed & (1 << 8) else value_10._fields[8])
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_12)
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9(state, local_t2p_l6330_2f8fb7c533_0, local_t2p_l6331_8055126377_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_5_cee6901bf9 = True
    with state._heap.frame(state, (local_t2p_l6330_2f8fb7c533_0, local_t2p_l6331_8055126377_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6331_8055126377_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6330_2f8fb7c533_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8)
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed(state, local_t2p_l6332_7f7f982c21_0, local_t2p_l6333_ef2f1e4389_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_57cc5cceed = True
    with state._heap.frame(state, (local_t2p_l6332_7f7f982c21_0, local_t2p_l6333_ef2f1e4389_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6333_ef2f1e4389_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6332_7f7f982c21_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_5b87ad6e3b(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8)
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d(state, local_t2p_l6334_a3a5dbbf63_0, local_t2p_l6335_324d225c10_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_7_fa9a90af2d = True
    with state._heap.frame(state, (local_t2p_l6334_a3a5dbbf63_0, local_t2p_l6335_324d225c10_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6334_a3a5dbbf63_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6335_324d225c10_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_4, value_6)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_8)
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584(state, local_t2p_l6336_6c32866c1f_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_2542e8b584 = True
    with state._heap.frame(state, (local_t2p_l6336_6c32866c1f_0,)) as _roots:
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

def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122(state, local_t2p_l6337_9ec677d221_0):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_eeb34ea122"
    with state._heap.frame(state, (local_t2p_l6337_9ec677d221_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6337_9ec677d221_0.get()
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98(state, local_t2p_l6338_53c84a18b4_0, local_t2p_l6339_26075af7e5_1) -> bool:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_0591b50d98 = True
    with state._heap.frame(state, (local_t2p_l6338_53c84a18b4_0, local_t2p_l6339_26075af7e5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: browser AbortSignal owner is not installed")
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3(state, local_t2p_l6340_524ca78b70_0, local_t2p_l6341_d605abdca1_1, local_t2p_l6342_cb7b3a66cc_2, local_t2p_l6343_23a57b03e8_3, local_t2p_l6344_da172ccfe4_4, local_t2p_l6345_1fb5c5f12a_5, local_t2p_l6346_cb5b2a0dd3_6) -> None:
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_9_933a2d17d3 = True
    with state._heap.frame(state, (local_t2p_l6340_524ca78b70_0, local_t2p_l6341_d605abdca1_1, local_t2p_l6342_cb7b3a66cc_2, local_t2p_l6343_23a57b03e8_3, local_t2p_l6344_da172ccfe4_4, local_t2p_l6345_1fb5c5f12a_5, local_t2p_l6346_cb5b2a0dd3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("t2p: browser AbortSignal owner is not installed")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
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

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de(state, local_t2p_l6347_4f66be51b9_0, local_t2p_l6348_9047630dcd_1, local_t2p_l6349_bafd3b11ac_2, local_t2p_l6350_081eef937c_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_52d604f9de"
    with state._heap.frame(state, (local_t2p_l6347_4f66be51b9_0, local_t2p_l6348_9047630dcd_1, local_t2p_l6349_bafd3b11ac_2, local_t2p_l6350_081eef937c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6347_4f66be51b9_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6349_bafd3b11ac_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6350_081eef937c_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6348_9047630dcd_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_events_ts_jsBrowserEventO_5d30640dac(state, value_6, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976(state, local_t2p_l6351_9c4d87e5f5_0, local_t2p_l6352_f1cb6c3c98_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_fbecd99976 = True
    with state._heap.frame(state, (local_t2p_l6351_9c4d87e5f5_0, local_t2p_l6352_f1cb6c3c98_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'EventTarget': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31(state, local_t2p_l6353_2c7a30c4df_0, local_t2p_l6354_5303005c85_1, local_t2p_l6355_2ddcd50305_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ee4a9b1b31"
    with state._heap.frame(state, (local_t2p_l6353_2c7a30c4df_0, local_t2p_l6354_5303005c85_1, local_t2p_l6355_2ddcd50305_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6353_2c7a30c4df_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6354_5303005c85_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_5, value_8)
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
            try:
                value_10 = local_t2p_l6354_5303005c85_1.get()
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6(state, local_t2p_l6356_7dbf6131b7_0, local_t2p_l6357_9fed5f5097_1):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_e6b0b5f9c6 = True
    with state._heap.frame(state, (local_t2p_l6356_7dbf6131b7_0, local_t2p_l6357_9fed5f5097_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'Event': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3(state, local_t2p_l6358_aa16159158_0, local_t2p_l6359_4199fbbcae_1, local_t2p_l6360_4da2700e68_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3, unit_51fda80c043a, unit_a3f5c78ce292, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_ae412095a3 = True
    with state._heap.frame(state, (local_t2p_l6358_aa16159158_0, local_t2p_l6359_4199fbbcae_1, local_t2p_l6360_4da2700e68_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6361_b4ef647868_3 = "Failed to construct 'Event': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6360_4da2700e68_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6361_b4ef647868_3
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
                value_11 = local_t2p_l6360_4da2700e68_2.get()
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
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6361_b4ef647868_3
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_17, value_19)
                local_t2p_l6362_b382f491e1_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l6360_4da2700e68_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l6363_e0bed81098_25 = value_25
                _roots.scopes[-1].append(local_t2p_l6363_e0bed81098_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l6363_e0bed81098_25
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l6361_b4ef647868_3
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_rt_browser_events_ts_dictionary_3810_c93337086e(state, value_29, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l6363_e0bed81098_25
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("bubbles")
                _stmt_stack[-1].append(value_36)
                value_37 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38)
                local_t2p_l6364_ae9e73af29_39 = value_39
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l6363_e0bed81098_25
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("cancelable")
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46)
                local_t2p_l6365_7e316e187d_47 = value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l6363_e0bed81098_25
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("composed")
                _stmt_stack[-1].append(value_52)
                value_53 = fn_t2p_rt_browser_events_ts_option_4015____d5f045f47f(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54)
                local_t2p_l6366_a6c327e867_55 = value_55
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l6358_aa16159158_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("Event")
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l6362_b382f491e1_20
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l6364_ae9e73af29_39
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l6365_7e316e187d_47
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l6366_a6c327e867_55
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_58, value_59, value_61, value_63, value_65, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l6367_4376256e81_69 = value_69
                _roots.scopes[-1].append(local_t2p_l6367_4376256e81_69)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l6367_4376256e81_69
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                _stmt_stack[-1].append(value_73)
                value_74 = _storage._read_tag_722c8d56560652(value_73, _roots.operands[-1])
                value_75 = value_74 == 7
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l6359_4199fbbcae_1.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = _storage._read_tag_722c8d56560652(value_77, _roots.operands[-1])
                    value_79 = value_78 == 7
                    value_76 = value_79
                if value_76:
                    try:
                        value_80 = None
                        try:
                            value_82 = local_t2p_l6367_4376256e81_69
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                            if value_84.tag != 7:
                                raise PortableFault(1, None)
                            value_85 = value_84._read(0)
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85.get()
                            value_81 = value_86
                        except PortableFault as value_87:
                            value_80 = value_87
                            value_81 = None
                        value_88 = local_t2p_l6359_4199fbbcae_1.get()
                        if value_88.tag != 7:
                            raise PortableFault(1, None)
                        value_89 = value_88._read(0)
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89.get()
                        value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                        value_92 = _storage._copy_722c8d56560652(value_91, False)
                        if value_80 is not None:
                            raise value_80
                        value_81._cell(0).value = _storage._store_722c8d56560652(value_81._cell(0).value, value_92)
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
                value_93 = local_t2p_l6367_4376256e81_69
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _roots.operands[0].append(value_96)
                return value_96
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9(state, local_t2p_l6368_6d9e5dec76_0, local_t2p_l6369_290b5fdf21_1, local_t2p_l6370_33a1bad84a_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dff7063cb9 = True
    with state._heap.frame(state, (local_t2p_l6368_6d9e5dec76_0, local_t2p_l6369_290b5fdf21_1, local_t2p_l6370_33a1bad84a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6368_6d9e5dec76_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6369_290b5fdf21_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6371_1c981e2214_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6371_1c981e2214_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l6371_1c981e2214_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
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
            try:
                value_17 = local_t2p_l6371_1c981e2214_9
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _roots.operands[0].append(value_20)
                return value_20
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff(state, local_t2p_l6372_ceee3d44bb_0, local_t2p_l6373_f0eba7dda6_1, local_t2p_l6374_eac352b5fe_2, local_t2p_l6375_37e60cdd49_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_a30f300cff = True
    with state._heap.frame(state, (local_t2p_l6372_ceee3d44bb_0, local_t2p_l6373_f0eba7dda6_1, local_t2p_l6374_eac352b5fe_2, local_t2p_l6375_37e60cdd49_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6372_ceee3d44bb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6374_eac352b5fe_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l6376_33e32325a6_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6376_33e32325a6_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l6373_f0eba7dda6_1.get()
                value_13 = value_12 == "type"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l6376_33e32325a6_10
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_17)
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
                value_19 = local_t2p_l6373_f0eba7dda6_1.get()
                value_20 = value_19 == "target"
                value_21 = value_20
                if not value_20:
                    value_22 = local_t2p_l6373_f0eba7dda6_1.get()
                    value_23 = value_22 == "srcElement"
                    value_21 = value_23
                if value_21:
                    try:
                        value_24 = local_t2p_l6376_33e32325a6_10
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[9].get() if value_25._addressed & (1 << 9) else value_25._fields[9])
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _roots.operands[0].append(value_27)
                        return value_27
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
                value_28 = local_t2p_l6373_f0eba7dda6_1.get()
                value_29 = value_28 == "currentTarget"
                if value_29:
                    try:
                        value_30 = local_t2p_l6376_33e32325a6_10
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[10].get() if value_31._addressed & (1 << 10) else value_31._fields[10])
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l6373_f0eba7dda6_1.get()
                value_35 = value_34 == "eventPhase"
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l6376_33e32325a6_10
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        _roots.operands[0].append(value_40)
                        return value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l6373_f0eba7dda6_1.get()
                value_42 = value_41 == "bubbles"
                if value_42:
                    value_44 = local_t2p_l6376_33e32325a6_10
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                    value_43 = value_46
                else:
                    value_47 = local_t2p_l6373_f0eba7dda6_1.get()
                    value_48 = value_47 == "cancelable"
                    if value_48:
                        value_50 = local_t2p_l6376_33e32325a6_10
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[6].get() if value_51._addressed & (1 << 6) else value_51._fields[6])
                        value_49 = value_52
                    else:
                        value_53 = local_t2p_l6373_f0eba7dda6_1.get()
                        value_54 = value_53 == "composed"
                        if value_54:
                            value_56 = local_t2p_l6376_33e32325a6_10
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = (value_57._fields[7].get() if value_57._addressed & (1 << 7) else value_57._fields[7])
                            value_55 = value_58
                        else:
                            value_59 = local_t2p_l6373_f0eba7dda6_1.get()
                            value_60 = value_59 == "defaultPrevented"
                            if value_60:
                                value_62 = local_t2p_l6376_33e32325a6_10
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = (value_63._fields[14].get() if value_63._addressed & (1 << 14) else value_63._fields[14])
                                value_61 = value_64
                            else:
                                value_65 = local_t2p_l6373_f0eba7dda6_1.get()
                                value_66 = value_65 == "cancelBubble"
                                if value_66:
                                    value_68 = local_t2p_l6376_33e32325a6_10
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = (value_69._fields[16].get() if value_69._addressed & (1 << 16) else value_69._fields[16])
                                    value_67 = value_70
                                else:
                                    value_71 = local_t2p_l6376_33e32325a6_10
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = (value_72._fields[14].get() if value_72._addressed & (1 << 14) else value_72._fields[14])
                                    value_74 = not (value_73)
                                    value_67 = value_74
                                value_61 = value_67
                            value_55 = value_61
                        value_49 = value_55
                    value_43 = value_49
                value_75 = _Cell(value_43)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d(state, local_t2p_l6377_ded2b0dc3f_0, local_t2p_l6378_b84c2c477a_1, local_t2p_l6379_5a67dba3d6_2, local_t2p_l6380_03d31c008e_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_5f43e9511d = True
    with state._heap.frame(state, (local_t2p_l6377_ded2b0dc3f_0, local_t2p_l6378_b84c2c477a_1, local_t2p_l6379_5a67dba3d6_2, local_t2p_l6380_03d31c008e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6377_ded2b0dc3f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6379_5a67dba3d6_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l6381_1d5cbd90b5_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6381_1d5cbd90b5_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l6380_03d31c008e_3.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: zero-argument Event setter needs its original protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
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
                value_20 = local_t2p_l6378_b84c2c477a_1.get()
                value_21 = value_20 == "cancelBubble"
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l6380_03d31c008e_3.get()
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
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
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28)
                        if value_29:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l6381_1d5cbd90b5_10
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_31, value_32)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l6380_03d31c008e_3.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = 0.0
                        if math.isnan(value_36):
                            value_36 = 0
                        elif math.isinf(value_36):
                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                        else:
                            value_36 = int(value_36)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        if value_37 < 0 or value_37 >= len(value_35.cells):
                            raise PortableFault(1, None)
                        value_38 = value_35.cells[value_37].get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40)
                        value_42 = not (value_41)
                        if value_42:
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l6381_1d5cbd90b5_10
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_44)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9(state, local_t2p_l6382_e73bf715d7_0, local_t2p_l6383_64dbe27c07_1, local_t2p_l6384_f9aa425b9c_2, local_t2p_l6385_9dc8e923cb_3):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_19925e2fe9 = True
    with state._heap.frame(state, (local_t2p_l6382_e73bf715d7_0, local_t2p_l6383_64dbe27c07_1, local_t2p_l6384_f9aa425b9c_2, local_t2p_l6385_9dc8e923cb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6382_e73bf715d7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6384_f9aa425b9c_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l6386_4e0819fcce_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6386_4e0819fcce_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l6383_64dbe27c07_1.get()
                value_13 = value_12 == "preventDefault"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l6386_4e0819fcce_10
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l6386_4e0819fcce_10
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l6383_64dbe27c07_1.get()
                        value_20 = value_19 == "stopImmediatePropagation"
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_522b7ac1d9(state, value_18, value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865(state, local_t2p_l6387_39072b4057_0, local_t2p_l6388_7687dd0294_1, local_t2p_l6389_0f9ab817a6_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_1a8fc52865 = True
    with state._heap.frame(state, (local_t2p_l6387_39072b4057_0, local_t2p_l6388_7687dd0294_1, local_t2p_l6389_0f9ab817a6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6387_39072b4057_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6388_7687dd0294_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_12)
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

_linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = False
def fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da(state, local_t2p_l6390_cd84d5608f_0, local_t2p_l6391_f244f55d69_1, local_t2p_l6392_72c5361a04_2):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da"
    global _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_events_ts_t2p_static_fn_1_dd3396c8da = True
    with state._heap.frame(state, (local_t2p_l6390_cd84d5608f_0, local_t2p_l6391_f244f55d69_1, local_t2p_l6392_72c5361a04_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6390_cd84d5608f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6391_f244f55d69_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6393_1965959120_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6393_1965959120_9)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = _Vector([], 0)
                        local_t2p_l6394_fd92d99cf7_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l6394_fd92d99cf7_11)
                    value_14 = value_13
                local_t2p_l6395_c0f7ede430_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6395_c0f7ede430_14)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6396_55efd35139_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l6396_55efd35139_15
                            value_18 = local_t2p_l6393_1965959120_9
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[20].get() if value_19._addressed & (1 << 20) else value_19._fields[20])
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
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l6395_c0f7ede430_14
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l6393_1965959120_9
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = (value_30._fields[20].get() if value_30._addressed & (1 << 20) else value_30._fields[20])
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l6396_55efd35139_15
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
                                _stmt_stack[-1].append(value_36)
                                value_37 = _storage._copy_722c8d56560652(value_36, False)
                                _stmt_stack[-1].append(value_37)
                                value_38 = value_28.capacity
                                try:
                                    value_28.cells.append(_Cell(value_37))
                                    value_39 = len(value_28.cells)
                                    value_28.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                                    if value_28.capacity != value_38:
                                        value_28.owner = object()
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
                                value_40 = local_t2p_l6396_55efd35139_15
                                value_41 = value_40 + 1.0
                                local_t2p_l6396_55efd35139_15 = value_41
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
                value_42 = local_t2p_l6395_c0f7ede430_14
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_43)
                _stmt_stack[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l71385_13e04cb873_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71385_13e04cb873_1)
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

def fn_t2p_rt_browser_events_ts_t2p_u7432705f72_f34b7befdc(state):
    "Generated function: fn_t2p_rt_browser_events_ts_t2p_u7432705f72_f34b7befdc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_events_ts_noEvents_1318___4f577b617f(state)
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
