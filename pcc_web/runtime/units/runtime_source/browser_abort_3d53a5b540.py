# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_abort_ts_AbortBinding_706_73b3de16dc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f733431363236663732373434323639366536343639366536373566333733303336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

    @property
    def _slot_capture_460ee6aa3a(self):
        return self._cell(3)

class Type_t2p_rt_browser_abort_ts_Signal_835____251e088370(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f733533363936373665363136633566333833333335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(0)

    @property
    def _slot_sources_878a52fc5f(self):
        return self._cell(1)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(2)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(3)

    @property
    def _slot_aborted_a2d1c681df(self):
        return self._cell(4)

    @property
    def _slot_reason_8fcfccf675(self):
        return self._cell(5)

    @property
    def _slot_bindings_1f7378b5c1(self):
        return self._cell(6)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(7)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(8)

class Type_t2p_rt_browser_abort_ts_Controller_1035__99c0f36544(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f73343336663665373437323666366336633635373235663331333033333335"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_signal_d041924c15(self):
        return self._cell(1)

class Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d1c6604184(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f733461373334323732366637373733363537323431363236663732373435663331333133313331"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_controllers_9813899269(self):
        return self._cell(1)

    @property
    def _slot_signals_c1d2c1df9e(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033 = False
def fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, local_t2p_l6397_34ee737548_0, local_t2p_l6398_639febf0e8_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033"
    global _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033 = True
    with state._heap.frame(state, (local_t2p_l6397_34ee737548_0, local_t2p_l6398_639febf0e8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6399_630e9ec092_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l6399_630e9ec092_2
                            value_5 = local_t2p_l6397_34ee737548_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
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
                                value_14 = local_t2p_l6398_639febf0e8_1.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _storage._copy_722c8d56560652(value_14, False)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l6397_34ee737548_0.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l6399_630e9ec092_2
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                                _stmt_stack[-1].append(value_26)
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_16, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l6397_34ee737548_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l6399_630e9ec092_2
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
                                value_38 = local_t2p_l6399_630e9ec092_2
                                value_39 = value_38 + 1.0
                                local_t2p_l6399_630e9ec092_2 = value_39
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
                value_40 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40)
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
            try:
                value_42 = local_t2p_l6397_34ee737548_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7 = False
def fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, local_t2p_l6400_3aea37731f_0, local_t2p_l6401_547c7200b0_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7"
    global _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7 = True
    with state._heap.frame(state, (local_t2p_l6400_3aea37731f_0, local_t2p_l6401_547c7200b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6402_c2fd9e9bf7_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l6402_c2fd9e9bf7_2
                            value_5 = local_t2p_l6400_3aea37731f_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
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
                                value_14 = local_t2p_l6401_547c7200b0_1.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _storage._copy_722c8d56560652(value_14, False)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l6400_3aea37731f_0.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l6402_c2fd9e9bf7_2
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _stmt_stack[-1].append(value_26)
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_16, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l6400_3aea37731f_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l6402_c2fd9e9bf7_2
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
                                value_38 = local_t2p_l6402_c2fd9e9bf7_2
                                value_39 = value_38 + 1.0
                                local_t2p_l6402_c2fd9e9bf7_2 = value_39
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
                value_40 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40)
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
            try:
                value_42 = local_t2p_l6400_3aea37731f_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa = False
def fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, local_t2p_l6403_e4c9eb5b35_0):
    "Generated function: fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa"
    global _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa = True
    with state._heap.frame(state, (local_t2p_l6403_e4c9eb5b35_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6403_e4c9eb5b35_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l6404_a9ebb170b3_16 = value_16
                _roots.scopes[-1].append(local_t2p_l6404_a9ebb170b3_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l6403_e4c9eb5b35_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6404_a9ebb170b3_16
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l6405_03316d618e_25 = value_25
                _roots.scopes[-1].append(local_t2p_l6405_03316d618e_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_27 = local_t2p_l6403_e4c9eb5b35_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = len(value_30.cells)
                        value_32 = int(value_31) & ((1 << 64) - 1)
                        value_33 = float(value_32)
                        with _roots.heap.scope_context:
                            try:
                                value_34 = local_t2p_l6403_e4c9eb5b35_0.get()
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                value_38 = len(value_37.cells)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                value_40 = float(value_39)
                                value_41 = _Cell(value_40)
                                value_42 = _Vector([value_41], 1)
                                local_t2p_l6406_97d3c15d78_42 = _roots.bind(_Cell(value_42))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = _roots.keep(local_t2p_l6406_97d3c15d78_42)
                            value_45 = value_44
                        value_46 = local_t2p_l6404_a9ebb170b3_16
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l6405_03316d618e_25
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_49)
                        with _roots.heap.scope_context:
                            try:
                                value_50 = _Vector([], 0)
                                local_t2p_l6407_eb865fe1e5_50 = _roots.bind(_Cell(value_50))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = _roots.keep(local_t2p_l6407_eb865fe1e5_50)
                            value_53 = value_52
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _roots.keep(Type_t2p_rt_browser_abort_ts_Signal_835____251e088370(value_33, value_45, value_47, value_48, False, value_49, value_53, value_54, value_55))
                        local_t2p_l6408_f06e313bcf_56 = _roots.bind(_Cell(value_56))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l6408_f06e313bcf_56)
                    value_59 = value_58
                local_t2p_l6409_2449cbb814_59 = value_59
                _roots.scopes[-1].append(local_t2p_l6409_2449cbb814_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l6404_a9ebb170b3_16
                value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                value_63 = value_62 == 7
                if value_63:
                    try:
                        value_64 = None
                        try:
                            value_66 = local_t2p_l6404_a9ebb170b3_16
                            if value_66.tag != 7:
                                raise PortableFault(1, None)
                            value_67 = value_66._read(0)
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            value_65 = value_68
                        except PortableFault as value_69:
                            value_64 = value_69
                            value_65 = None
                        if value_64 is not None:
                            raise value_64
                        value_65._cell(10).value = True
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
                value_70 = local_t2p_l6403_e4c9eb5b35_0.get()
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l6409_2449cbb814_59
                value_75 = value_73.capacity
                try:
                    value_73.cells.append(_Cell(value_74))
                    value_76 = len(value_73.cells)
                    value_73.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                    if value_73.capacity != value_75:
                        value_73.owner = object()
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
                value_77 = local_t2p_l6409_2449cbb814_59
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

_linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e = False
def fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, local_t2p_l6410_539d149342_0, local_t2p_l6411_cef7b3cde4_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e"
    global _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e = True
    with state._heap.frame(state, (local_t2p_l6410_539d149342_0, local_t2p_l6411_cef7b3cde4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6411_cef7b3cde4_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    value_7 = local_t2p_l6410_539d149342_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("AbortError")
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell("signal is aborted without reason")
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1b67cb8f51(state, value_12, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_6 = value_15
                else:
                    value_16 = local_t2p_l6411_cef7b3cde4_1.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_6 = value_17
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

_linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319 = False
def fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319(state, local_t2p_l6412_84099ccb17_0, local_t2p_l6413_823b2a097c_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319"
    global _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319 = True
    with state._heap.frame(state, (local_t2p_l6412_84099ccb17_0, local_t2p_l6413_823b2a097c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l6414_64284d0821_2 = "Failed to execute 'any' on 'AbortSignal': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6413_823b2a097c_1.get()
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
                        value_10 = local_t2p_l6414_64284d0821_2
                        value_11 = value_10 + "1 argument required, but only 0 present."
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12)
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
                value_14 = local_t2p_l6413_823b2a097c_1.get()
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
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 != 7
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l6414_64284d0821_2
                        value_22 = value_21 + "The provided value cannot be converted to a sequence."
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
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
                value_25 = local_t2p_l6413_823b2a097c_1.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = 0.0
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_29 = value_26.cells[value_28].get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l6414_64284d0821_2
                value_33 = value_32 + "The object must have a callable @@iterator property."
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02(state, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l6415_705a115dac_35 = value_35
                _roots.scopes[-1].append(local_t2p_l6415_705a115dac_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = _Vector([], 0)
                        local_t2p_l6416_aebafea8c6_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l6416_aebafea8c6_37)
                    value_40 = value_39
                local_t2p_l6417_346c26da05_40 = _roots.bind(_Cell(value_40))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l6415_705a115dac_35
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(0.0)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_44, value_45)
                local_t2p_l6418_178bdb92fd_46 = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l6418_178bdb92fd_46
                        value_49 = value_48 >= 0.0
                        value_50 = value_49
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_50:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l6415_705a115dac_35
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l6418_178bdb92fd_46
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_53, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l6419_ecebcb4fef_56 = _roots.bind(_Cell(value_56))
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l6420_b9dbb1beb9_57 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l6421_fcf9035270_58 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_60 = local_t2p_l6421_fcf9035270_58
                                            value_61 = local_t2p_l6412_84099ccb17_0.get()
                                            if value_61 is None:
                                                raise PortableFault(1, None)
                                            value_62 = value_61.get()
                                            value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                            if value_63 is None:
                                                raise PortableFault(1, None)
                                            value_64 = value_63.get()
                                            value_65 = len(value_64.cells)
                                            value_66 = int(value_65) & ((1 << 64) - 1)
                                            value_67 = float(value_66)
                                            value_68 = value_60 < value_67
                                            value_69 = value_68
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_69:
                                            break
                                        try:
                                            def value_70():
                                                nonlocal local_t2p_l6414_64284d0821_2, local_t2p_l6418_178bdb92fd_46, local_t2p_l6420_b9dbb1beb9_57, local_t2p_l6421_fcf9035270_58
                                                with _roots.heap.statement_context:
                                                    value_71 = local_t2p_l6419_ecebcb4fef_56.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = _storage._copy_722c8d56560652(value_71, False)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = local_t2p_l6412_84099ccb17_0.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = (value_75._fields[2].get() if value_75._addressed & (1 << 2) else value_75._fields[2])
                                                    _stmt_stack[-1].append(value_76)
                                                    if value_76 is None:
                                                        raise PortableFault(1, None)
                                                    value_77 = value_76.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = local_t2p_l6421_fcf9035270_58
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
                                                    _stmt_stack[-1].append(value_81)
                                                    if value_81 is None:
                                                        raise PortableFault(1, None)
                                                    value_82 = value_81.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = (value_82._fields[2].get() if value_82._addressed & (1 << 2) else value_82._fields[2])
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _storage._copy_722c8d56560652(value_83, False)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_73, value_85)
                                                    if value_86:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l6417_346c26da05_40.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = local_t2p_l6412_84099ccb17_0.get()
                                                            _stmt_stack[-1].append(value_89)
                                                            if value_89 is None:
                                                                raise PortableFault(1, None)
                                                            value_90 = value_89.get()
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                                                            _stmt_stack[-1].append(value_91)
                                                            if value_91 is None:
                                                                raise PortableFault(1, None)
                                                            value_92 = value_91.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = local_t2p_l6421_fcf9035270_58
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
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = value_88.capacity
                                                            try:
                                                                value_88.cells.append(_Cell(value_96))
                                                                value_98 = len(value_88.cells)
                                                                value_88.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                                                                if value_88.capacity != value_97:
                                                                    value_88.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        try:
                                                            local_t2p_l6420_b9dbb1beb9_57 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_70()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_99():
                                                nonlocal local_t2p_l6414_64284d0821_2, local_t2p_l6418_178bdb92fd_46, local_t2p_l6420_b9dbb1beb9_57, local_t2p_l6421_fcf9035270_58
                                                try:
                                                    value_100 = local_t2p_l6421_fcf9035270_58
                                                    value_101 = value_100 + 1.0
                                                    local_t2p_l6421_fcf9035270_58 = value_101
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_99()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_102 = local_t2p_l6420_b9dbb1beb9_57
                                value_103 = not (value_102)
                                if value_103:
                                    _stmt_stack.append([])
                                    try:
                                        value_104 = local_t2p_l6415_705a115dac_35
                                        value_105 = _storage._copy_722c8d56560652(value_104, False)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_106)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = local_t2p_l6414_64284d0821_2
                                        value_109 = value_108 + "Failed to convert value to 'AbortSignal'."
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_110)
                                        _stmt_stack[-1].append(value_111)
                                        _roots.operands[0].append(value_111)
                                        return value_111
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_112 = local_t2p_l6415_705a115dac_35
                                value_113 = _storage._copy_722c8d56560652(value_112, False)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l6418_178bdb92fd_46
                                value_116 = value_115 + 1.0
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_114, value_117)
                                local_t2p_l6418_178bdb92fd_46 = value_118
                            except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l6412_84099ccb17_0.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_120)
                _stmt_stack[-1].append(value_121)
                local_t2p_l6422_591f54e745_121 = _roots.bind(_Cell(value_121))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = None
                try:
                    value_125 = local_t2p_l6422_591f54e745_121.get()
                    _stmt_stack[-1].append(value_125)
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125.get()
                    _stmt_stack[-1].append(value_126)
                    value_124 = value_126
                except PortableFault as value_127:
                    value_123 = value_127
                    value_124 = None
                with _roots.heap.scope_context:
                    try:
                        value_128 = _Vector([], 0)
                        local_t2p_l6423_8e6c104431_128 = _roots.bind(_Cell(value_128))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = _roots.keep(local_t2p_l6423_8e6c104431_128)
                    value_131 = value_130
                if value_123 is not None:
                    raise value_123
                value_124._cell(1).value = value_131
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6424_fe1d9a9dbc_131 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_133 = local_t2p_l6424_fe1d9a9dbc_131
                            value_134 = local_t2p_l6417_346c26da05_40.get()
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            value_136 = len(value_135.cells)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            value_138 = float(value_137)
                            value_139 = value_133 < value_138
                            value_140 = value_139
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_140:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_141 = local_t2p_l6417_346c26da05_40.get()
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    value_143 = local_t2p_l6424_fe1d9a9dbc_131
                                    value_144 = value_143
                                    if math.isnan(value_144):
                                        value_144 = 0
                                    elif math.isinf(value_144):
                                        value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                                    else:
                                        value_144 = int(value_144)
                                    value_145 = int(value_144) & ((1 << 64) - 1)
                                    if value_145 < 0 or value_145 >= len(value_142.cells):
                                        raise PortableFault(1, None)
                                    value_146 = value_142.cells[value_145].get()
                                    local_t2p_l6425_61ff743527_146 = _roots.bind(_Cell(value_146))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_148 = local_t2p_l6425_61ff743527_146.get()
                                    _stmt_stack[-1].append(value_148)
                                    if value_148 is None:
                                        raise PortableFault(1, None)
                                    value_149 = value_148.get()
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = (value_149._fields[4].get() if value_149._addressed & (1 << 4) else value_149._fields[4])
                                    if value_150:
                                        def value_151():
                                            nonlocal local_t2p_l6414_64284d0821_2, local_t2p_l6418_178bdb92fd_46, local_t2p_l6424_fe1d9a9dbc_131
                                            try:
                                                value_152 = None
                                                try:
                                                    value_154 = local_t2p_l6422_591f54e745_121.get()
                                                    if value_154 is None:
                                                        raise PortableFault(1, None)
                                                    value_155 = value_154.get()
                                                    value_153 = value_155
                                                except PortableFault as value_156:
                                                    value_152 = value_156
                                                    value_153 = None
                                                if value_152 is not None:
                                                    raise value_152
                                                value_153._cell(4).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_157 = None
                                                try:
                                                    value_159 = local_t2p_l6422_591f54e745_121.get()
                                                    if value_159 is None:
                                                        raise PortableFault(1, None)
                                                    value_160 = value_159.get()
                                                    value_158 = value_160
                                                except PortableFault as value_161:
                                                    value_157 = value_161
                                                    value_158 = None
                                                value_162 = local_t2p_l6425_61ff743527_146.get()
                                                if value_162 is None:
                                                    raise PortableFault(1, None)
                                                value_163 = value_162.get()
                                                value_164 = (value_163._fields[5].get() if value_163._addressed & (1 << 5) else value_163._fields[5])
                                                value_165 = _storage._copy_722c8d56560652(value_164, False)
                                                if value_157 is not None:
                                                    raise value_157
                                                value_158._cell(5).value = _storage._store_722c8d56560652(value_158._cell(5).value, value_165)
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_166 = None
                                                try:
                                                    value_168 = local_t2p_l6422_591f54e745_121.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    if value_168 is None:
                                                        raise PortableFault(1, None)
                                                    value_169 = value_168.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_167 = value_169
                                                except PortableFault as value_170:
                                                    value_166 = value_170
                                                    value_167 = None
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_171 = _Vector([], 0)
                                                        local_t2p_l6426_276ffa1285_171 = _roots.bind(_Cell(value_171))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_173 = _roots.keep(local_t2p_l6426_276ffa1285_171)
                                                    value_174 = value_173
                                                if value_166 is not None:
                                                    raise value_166
                                                value_167._cell(1).value = value_174
                                            _stmt_stack.append([])
                                            try:
                                                value_175 = local_t2p_l6422_591f54e745_121.get()
                                                _stmt_stack[-1].append(value_175)
                                                if value_175 is None:
                                                    raise PortableFault(1, None)
                                                value_176 = value_175.get()
                                                _stmt_stack[-1].append(value_176)
                                                value_177 = (value_176._fields[2].get() if value_176._addressed & (1 << 2) else value_176._fields[2])
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = _storage._copy_722c8d56560652(value_177, False)
                                                _stmt_stack[-1].append(value_178)
                                                _roots.operands[0].append(value_178)
                                                return (value_178,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_151()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l6427_158e6c43c0_178 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_180 = local_t2p_l6427_158e6c43c0_178
                                                value_181 = local_t2p_l6425_61ff743527_146.get()
                                                if value_181 is None:
                                                    raise PortableFault(1, None)
                                                value_182 = value_181.get()
                                                value_183 = (value_182._fields[1].get() if value_182._addressed & (1 << 1) else value_182._fields[1])
                                                if value_183 is None:
                                                    raise PortableFault(1, None)
                                                value_184 = value_183.get()
                                                value_185 = len(value_184.cells)
                                                value_186 = int(value_185) & ((1 << 64) - 1)
                                                value_187 = float(value_186)
                                                value_188 = value_180 < value_187
                                                value_189 = value_188
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_189:
                                                break
                                            try:
                                                def value_190():
                                                    nonlocal local_t2p_l6414_64284d0821_2, local_t2p_l6418_178bdb92fd_46, local_t2p_l6424_fe1d9a9dbc_131, local_t2p_l6427_158e6c43c0_178
                                                    try:
                                                        value_191 = local_t2p_l6425_61ff743527_146.get()
                                                        if value_191 is None:
                                                            raise PortableFault(1, None)
                                                        value_192 = value_191.get()
                                                        value_193 = (value_192._fields[1].get() if value_192._addressed & (1 << 1) else value_192._fields[1])
                                                        if value_193 is None:
                                                            raise PortableFault(1, None)
                                                        value_194 = value_193.get()
                                                        value_195 = local_t2p_l6427_158e6c43c0_178
                                                        value_196 = value_195
                                                        if math.isnan(value_196):
                                                            value_196 = 0
                                                        elif math.isinf(value_196):
                                                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                                        else:
                                                            value_196 = int(value_196)
                                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                                        if value_197 < 0 or value_197 >= len(value_194.cells):
                                                            raise PortableFault(1, None)
                                                        value_198 = value_194.cells[value_197].get()
                                                        local_t2p_l6428_994cb05f52_198 = value_198
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l6429_ba7fe5f4d1_199 = False
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l6430_94138ad800_200 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_202 = local_t2p_l6430_94138ad800_200
                                                                    value_203 = local_t2p_l6422_591f54e745_121.get()
                                                                    if value_203 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_204 = value_203.get()
                                                                    value_205 = (value_204._fields[1].get() if value_204._addressed & (1 << 1) else value_204._fields[1])
                                                                    if value_205 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_206 = value_205.get()
                                                                    value_207 = len(value_206.cells)
                                                                    value_208 = int(value_207) & ((1 << 64) - 1)
                                                                    value_209 = float(value_208)
                                                                    value_210 = value_202 < value_209
                                                                    value_211 = value_210
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_211:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_212 = local_t2p_l6422_591f54e745_121.get()
                                                                        _stmt_stack[-1].append(value_212)
                                                                        if value_212 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_213 = value_212.get()
                                                                        _stmt_stack[-1].append(value_213)
                                                                        value_214 = (value_213._fields[1].get() if value_213._addressed & (1 << 1) else value_213._fields[1])
                                                                        _stmt_stack[-1].append(value_214)
                                                                        if value_214 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_215 = value_214.get()
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = local_t2p_l6430_94138ad800_200
                                                                        value_217 = value_216
                                                                        if math.isnan(value_217):
                                                                            value_217 = 0
                                                                        elif math.isinf(value_217):
                                                                            value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                                                                        else:
                                                                            value_217 = int(value_217)
                                                                        value_218 = int(value_217) & ((1 << 64) - 1)
                                                                        if value_218 < 0 or value_218 >= len(value_215.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_219 = value_215.cells[value_218].get()
                                                                        value_220 = local_t2p_l6428_994cb05f52_198
                                                                        value_221 = value_219 == value_220
                                                                        if value_221:
                                                                            try:
                                                                                local_t2p_l6429_ba7fe5f4d1_199 = True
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
                                                                        value_222 = local_t2p_l6430_94138ad800_200
                                                                        value_223 = value_222 + 1.0
                                                                        local_t2p_l6430_94138ad800_200 = value_223
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                    with _roots.heap.statement_context:
                                                        value_224 = local_t2p_l6429_ba7fe5f4d1_199
                                                        value_225 = not (value_224)
                                                        if value_225:
                                                            with _roots.heap.statement_context:
                                                                value_226 = local_t2p_l6422_591f54e745_121.get()
                                                                _stmt_stack[-1].append(value_226)
                                                                if value_226 is None:
                                                                    raise PortableFault(1, None)
                                                                value_227 = value_226.get()
                                                                _stmt_stack[-1].append(value_227)
                                                                value_228 = (value_227._fields[1].get() if value_227._addressed & (1 << 1) else value_227._fields[1])
                                                                _stmt_stack[-1].append(value_228)
                                                                if value_228 is None:
                                                                    raise PortableFault(1, None)
                                                                value_229 = value_228.get()
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = local_t2p_l6428_994cb05f52_198
                                                                value_231 = value_229.capacity
                                                                try:
                                                                    value_229.cells.append(_Cell(value_230))
                                                                    value_232 = len(value_229.cells)
                                                                    value_229.capacity = value_231 if value_232 <= value_231 else max(value_232, max(1, value_231 * 2))
                                                                    if value_229.capacity != value_231:
                                                                        value_229.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_190()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_233():
                                                    nonlocal local_t2p_l6414_64284d0821_2, local_t2p_l6418_178bdb92fd_46, local_t2p_l6424_fe1d9a9dbc_131, local_t2p_l6427_158e6c43c0_178
                                                    try:
                                                        value_234 = local_t2p_l6427_158e6c43c0_178
                                                        value_235 = value_234 + 1.0
                                                        local_t2p_l6427_158e6c43c0_178 = value_235
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_233()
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
                                value_236 = local_t2p_l6424_fe1d9a9dbc_131
                                value_237 = value_236 + 1.0
                                local_t2p_l6424_fe1d9a9dbc_131 = value_237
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
                value_238 = local_t2p_l6422_591f54e745_121.get()
                if value_238 is None:
                    raise PortableFault(1, None)
                value_239 = value_238.get()
                value_240 = (value_239._fields[2].get() if value_239._addressed & (1 << 2) else value_239._fields[2])
                value_241 = _storage._copy_722c8d56560652(value_240, False)
                _roots.operands[0].append(value_241)
                return value_241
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

_linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9 = False
def fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9(state, local_t2p_l6431_ca77037542_0, local_t2p_l6432_94ae4c9159_1, local_t2p_l6433_cfc64e50fb_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9"
    global _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9, unit_6ae9d39a37b1, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9 = True
    with state._heap.frame(state, (local_t2p_l6431_ca77037542_0, local_t2p_l6432_94ae4c9159_1, local_t2p_l6433_cfc64e50fb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l6434_f511ac9efd_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l6434_f511ac9efd_4)
                    value_7 = value_6
                local_t2p_l6435_4a59cee6d6_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                    value_9 = local_t2p_l6432_94ae4c9159_1.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    local_t2p_l6436_b10280135a_11 = value_11
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l6436_b10280135a_11
                            value_14 = local_t2p_l6431_ca77037542_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_13 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l6431_ca77037542_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l6436_b10280135a_11
                                    value_28 = value_27
                                    if math.isnan(value_28):
                                        value_28 = 0
                                    elif math.isinf(value_28):
                                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                    else:
                                        value_28 = int(value_28)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    if value_29 < 0 or value_29 >= len(value_26.cells):
                                        raise PortableFault(1, None)
                                    value_30 = value_26.cells[value_29].get()
                                    local_t2p_l6437_dcacb62039_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l6437_dcacb62039_30.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l6436_b10280135a_11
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
                                        value_35()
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
                                    try:
                                        local_t2p_l6438_ae5e69fe87_35 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_37 = local_t2p_l6438_ae5e69fe87_35
                                                value_38 = local_t2p_l6437_dcacb62039_30.get()
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                value_42 = len(value_41.cells)
                                                value_43 = int(value_42) & ((1 << 64) - 1)
                                                value_44 = float(value_43)
                                                value_45 = value_37 < value_44
                                                value_46 = value_45
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_46:
                                                break
                                            try:
                                                def value_47():
                                                    nonlocal local_t2p_l6436_b10280135a_11, local_t2p_l6438_ae5e69fe87_35
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l6437_dcacb62039_30.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        if value_48 is None:
                                                            raise PortableFault(1, None)
                                                        value_49 = value_48.get()
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                                        _stmt_stack[-1].append(value_50)
                                                        if value_50 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_50.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = local_t2p_l6438_ae5e69fe87_35
                                                        value_53 = value_52
                                                        if math.isnan(value_53):
                                                            value_53 = 0
                                                        elif math.isinf(value_53):
                                                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                                        else:
                                                            value_53 = int(value_53)
                                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                                        if value_54 < 0 or value_54 >= len(value_51.cells):
                                                            raise PortableFault(1, None)
                                                        value_55 = value_51.cells[value_54].get()
                                                        value_56 = local_t2p_l6432_94ae4c9159_1.get()
                                                        _stmt_stack[-1].append(value_56)
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                                        value_59 = value_55 == value_58
                                                        if value_59:
                                                            try:
                                                                value_60 = None
                                                                try:
                                                                    value_62 = local_t2p_l6437_dcacb62039_30.get()
                                                                    if value_62 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_63 = value_62.get()
                                                                    value_61 = value_63
                                                                except PortableFault as value_64:
                                                                    value_60 = value_64
                                                                    value_61 = None
                                                                if value_60 is not None:
                                                                    raise value_60
                                                                value_61._cell(4).value = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_65 = None
                                                                try:
                                                                    value_67 = local_t2p_l6437_dcacb62039_30.get()
                                                                    if value_67 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_68 = value_67.get()
                                                                    value_66 = value_68
                                                                except PortableFault as value_69:
                                                                    value_65 = value_69
                                                                    value_66 = None
                                                                value_70 = local_t2p_l6433_cfc64e50fb_2.get()
                                                                value_71 = _storage._copy_722c8d56560652(value_70, False)
                                                                if value_65 is not None:
                                                                    raise value_65
                                                                value_66._cell(5).value = _storage._store_722c8d56560652(value_66._cell(5).value, value_71)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_72 = None
                                                                try:
                                                                    value_74 = local_t2p_l6437_dcacb62039_30.get()
                                                                    _stmt_stack[-1].append(value_74)
                                                                    if value_74 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_75 = value_74.get()
                                                                    _stmt_stack[-1].append(value_75)
                                                                    value_73 = value_75
                                                                except PortableFault as value_76:
                                                                    value_72 = value_76
                                                                    value_73 = None
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_77 = _Vector([], 0)
                                                                        local_t2p_l6439_8b692fd407_77 = _roots.bind(_Cell(value_77))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_79 = _roots.keep(local_t2p_l6439_8b692fd407_77)
                                                                    value_80 = value_79
                                                                if value_72 is not None:
                                                                    raise value_72
                                                                value_73._cell(1).value = value_80
                                                            with _roots.heap.statement_context:
                                                                value_81 = local_t2p_l6435_4a59cee6d6_7.get()
                                                                _stmt_stack[-1].append(value_81)
                                                                if value_81 is None:
                                                                    raise PortableFault(1, None)
                                                                value_82 = value_81.get()
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = local_t2p_l6437_dcacb62039_30.get()
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = value_82.capacity
                                                                try:
                                                                    value_82.cells.append(_Cell(value_83))
                                                                    value_85 = len(value_82.cells)
                                                                    value_82.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                                                                    if value_82.capacity != value_84:
                                                                        value_82.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                value_47()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l6436_b10280135a_11, local_t2p_l6438_ae5e69fe87_35
                                                    try:
                                                        value_87 = local_t2p_l6438_ae5e69fe87_35
                                                        value_88 = value_87 + 1.0
                                                        local_t2p_l6438_ae5e69fe87_35 = value_88
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_86()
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
                                value_89 = local_t2p_l6436_b10280135a_11
                                value_90 = value_89 + 1.0
                                local_t2p_l6436_b10280135a_11 = value_90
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
                value_91 = local_t2p_l6431_ca77037542_0.get()
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                local_t2p_l6440_5dd4bea97a_93 = value_93
                _roots.scopes[-1].append(local_t2p_l6440_5dd4bea97a_93)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6441_26051437fc_94 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_96 = local_t2p_l6441_26051437fc_94
                            value_97 = local_t2p_l6435_4a59cee6d6_7.get()
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97.get()
                            value_99 = len(value_98.cells)
                            value_100 = int(value_99) & ((1 << 64) - 1)
                            value_101 = float(value_100)
                            value_102 = value_96 < value_101
                            value_103 = value_102
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_103:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_104 = local_t2p_l6435_4a59cee6d6_7.get()
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    value_106 = local_t2p_l6441_26051437fc_94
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
                                    local_t2p_l6442_8c197591c6_109 = _roots.bind(_Cell(value_109))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l6443_1ef95dedee_110 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_112 = local_t2p_l6443_1ef95dedee_110
                                                value_113 = local_t2p_l6442_8c197591c6_109.get()
                                                if value_113 is None:
                                                    raise PortableFault(1, None)
                                                value_114 = value_113.get()
                                                value_115 = (value_114._fields[6].get() if value_114._addressed & (1 << 6) else value_114._fields[6])
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                value_117 = len(value_116.cells)
                                                value_118 = int(value_117) & ((1 << 64) - 1)
                                                value_119 = float(value_118)
                                                value_120 = value_112 < value_119
                                                value_121 = value_120
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_121:
                                                break
                                            try:
                                                def value_122():
                                                    nonlocal local_t2p_l6441_26051437fc_94, local_t2p_l6443_1ef95dedee_110
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_123 = local_t2p_l6442_8c197591c6_109.get()
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            value_125 = (value_124._fields[6].get() if value_124._addressed & (1 << 6) else value_124._fields[6])
                                                            if value_125 is None:
                                                                raise PortableFault(1, None)
                                                            value_126 = value_125.get()
                                                            value_127 = local_t2p_l6443_1ef95dedee_110
                                                            value_128 = value_127
                                                            if math.isnan(value_128):
                                                                value_128 = 0
                                                            elif math.isinf(value_128):
                                                                value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                                            else:
                                                                value_128 = int(value_128)
                                                            value_129 = int(value_128) & ((1 << 64) - 1)
                                                            if value_129 < 0 or value_129 >= len(value_126.cells):
                                                                raise PortableFault(1, None)
                                                            value_130 = value_126.cells[value_129].get()
                                                            local_t2p_l6444_e25ac3a265_130 = value_130
                                                            _roots.scopes[-1].append(local_t2p_l6444_e25ac3a265_130)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_132 = local_t2p_l6444_e25ac3a265_130
                                                            if value_132 is None:
                                                                raise PortableFault(1, None)
                                                            value_133 = value_132.get()
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = (value_133._fields[0].get() if value_133._addressed & (1 << 0) else value_133._fields[0])
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = _Cell(value_134)
                                                            _stmt_stack[-1].append(value_135)
                                                            value_136 = local_t2p_l6444_e25ac3a265_130
                                                            if value_136 is None:
                                                                raise PortableFault(1, None)
                                                            value_137 = value_136.get()
                                                            _stmt_stack[-1].append(value_137)
                                                            value_138 = (value_137._fields[1].get() if value_137._addressed & (1 << 1) else value_137._fields[1])
                                                            value_139 = _Cell(value_138)
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = local_t2p_l6444_e25ac3a265_130
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = (value_141._fields[2].get() if value_141._addressed & (1 << 2) else value_141._fields[2])
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = _Cell(value_143)
                                                            _stmt_stack[-1].append(value_144)
                                                            value_145 = local_t2p_l6444_e25ac3a265_130
                                                            if value_145 is None:
                                                                raise PortableFault(1, None)
                                                            value_146 = value_145.get()
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = (value_146._fields[3].get() if value_146._addressed & (1 << 3) else value_146._fields[3])
                                                            value_148 = _Cell(value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_135, value_139, value_144, value_148)
                                                value_122()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_150():
                                                    nonlocal local_t2p_l6441_26051437fc_94, local_t2p_l6443_1ef95dedee_110
                                                    try:
                                                        value_151 = local_t2p_l6443_1ef95dedee_110
                                                        value_152 = value_151 + 1.0
                                                        local_t2p_l6443_1ef95dedee_110 = value_152
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_150()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_153 = None
                                    try:
                                        value_155 = local_t2p_l6442_8c197591c6_109.get()
                                        _stmt_stack[-1].append(value_155)
                                        if value_155 is None:
                                            raise PortableFault(1, None)
                                        value_156 = value_155.get()
                                        _stmt_stack[-1].append(value_156)
                                        value_154 = value_156
                                    except PortableFault as value_157:
                                        value_153 = value_157
                                        value_154 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_158 = _Vector([], 0)
                                            local_t2p_l6445_34ffb58eab_158 = _roots.bind(_Cell(value_158))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_160 = _roots.keep(local_t2p_l6445_34ffb58eab_158)
                                        value_161 = value_160
                                    if value_153 is not None:
                                        raise value_153
                                    value_154._cell(6).value = value_161
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l6440_5dd4bea97a_93
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell("Event")
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell("abort")
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(False)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(False)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(False)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(True)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_163, value_164, value_165, value_166, value_167, value_168, value_169)
                                    _stmt_stack[-1].append(value_170)
                                    local_t2p_l6446_aeab2e10d9_170 = value_170
                                    _roots.scopes[-1].append(local_t2p_l6446_aeab2e10d9_170)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_172 = local_t2p_l6440_5dd4bea97a_93
                                    if value_172 is None:
                                        raise PortableFault(1, None)
                                    value_173 = value_172.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = (value_173._fields[6].get() if value_173._addressed & (1 << 6) else value_173._fields[6])
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = local_t2p_l6442_8c197591c6_109.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = local_t2p_l6446_aeab2e10d9_170
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    def value_179(capture0, capture1):
                                        def invoke():
                                            return fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a(state, capture0, capture1)
                                        def clone():
                                            value_180 = capture0.get()
                                            value_181 = _Cell(value_180)
                                            value_182 = capture1.get()
                                            value_183 = _Cell(value_182)
                                            return value_179(value_181, value_183)
                                        return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a), (state, capture0, capture1,))
                                    value_184 = _roots.keep(value_179(value_176, value_178))
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_174.invoke(value_184)
                                    _stmt_stack[-1].append(value_185)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_186 = local_t2p_l6441_26051437fc_94
                                value_187 = value_186 + 1.0
                                local_t2p_l6441_26051437fc_94 = value_187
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
                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_188)
                _roots.operands[0].append(value_188)
                return value_188
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4 = False
def fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4(state, local_t2p_l6447_ec92b47a82_0):
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4"
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4 = True
    with state._heap.frame(state, (local_t2p_l6447_ec92b47a82_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l6447_ec92b47a82_0.get()
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l6448_bcc1d6fcd3_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l6448_bcc1d6fcd3_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l6449_df07d7e3f3_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = _roots.keep(local_t2p_l6449_df07d7e3f3_7)
                            value_10 = value_9
                        value_11 = _roots.keep(Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d1c6604184(value_2, value_6, value_10))
                        local_t2p_l6450_434bd544d0_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l6450_434bd544d0_11)
                    value_14 = value_13
                local_t2p_l6451_23659a32de_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6451_23659a32de_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l6447_ec92b47a82_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                local_t2p_l6452_1b66c9662e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l6452_1b66c9662e_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l6452_1b66c9662e_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("AbortController")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_21, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l6453_c955e79c3e_24 = value_24
                _roots.scopes[-1].append(local_t2p_l6453_c955e79c3e_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l6452_1b66c9662e_18
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("AbortController")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l6454_56f9bd8438_30 = value_30
                _roots.scopes[-1].append(local_t2p_l6454_56f9bd8438_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l6452_1b66c9662e_18
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l6455_93e9340ccf_36 = value_36
                _roots.scopes[-1].append(local_t2p_l6455_93e9340ccf_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("AbortController")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_80bdefe6f7(state, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l6456_59e50b698b_39 = value_39
                _roots.scopes[-1].append(local_t2p_l6456_59e50b698b_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l6453_c955e79c3e_24
                value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                value_43 = value_42 == 7
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = None
                        try:
                            value_46 = local_t2p_l6453_c955e79c3e_24
                            if value_46.tag != 7:
                                raise PortableFault(1, None)
                            value_47 = value_46._read(0)
                            _stmt_stack[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _stmt_stack[-1].append(value_48)
                            value_45 = value_48
                        except PortableFault as value_49:
                            value_44 = value_49
                            value_45 = None
                        value_50 = "AbortController"
                        def value_51():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_51()
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150), (state, ))
                        value_52 = _roots.keep(value_51())
                        value_53 = value_52
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6451_23659a32de_14
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        def value_56(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_57 = capture0.get()
                                value_58 = _Cell(value_57)
                                return value_56(value_58)
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17), (state, capture0,))
                        value_59 = _roots.keep(value_56(value_55))
                        value_60 = value_59
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l6456_59e50b698b_39
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(10, (value_50, value_53, value_60, value_64,))
                        _stmt_stack[-1].append(value_65)
                        if value_44 is not None:
                            raise value_44
                        value_45._cell(6).value = _storage._store_bd2038ed2e069f(value_45._cell(6).value, value_65)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l6454_56f9bd8438_30
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("AbortController.prototype")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("signal")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("get")
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l6451_23659a32de_14
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        return value_74(value_76)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04), (state, capture0,))
                value_77 = _roots.keep(value_74(value_73))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_68, value_69, value_70, value_71, value_78)
                _stmt_stack[-1].append(value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l6454_56f9bd8438_30
                value_81 = _storage._copy_722c8d56560652(value_80, False)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("AbortController.prototype")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("abort")
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("value")
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l6451_23659a32de_14
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                def value_88(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _Cell(value_89)
                        return value_88(value_90)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320), (state, capture0,))
                value_91 = _roots.keep(value_88(value_87))
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_82, value_83, value_84, value_85, value_92)
                _stmt_stack[-1].append(value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l6452_1b66c9662e_18
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(False)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_95, value_96, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("AbortSignal.constructor")
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("any")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("value")
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l6451_23659a32de_14
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                def value_105(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_106 = capture0.get()
                        value_107 = _Cell(value_106)
                        return value_105(value_107)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c), (state, capture0,))
                value_108 = _roots.keep(value_105(value_104))
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_99, value_100, value_101, value_102, value_109)
                _stmt_stack[-1].append(value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l6452_1b66c9662e_18
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(False)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_112, value_113, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("AbortSignal.constructor")
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("abort")
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("value")
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l6451_23659a32de_14
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                def value_122(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_123 = capture0.get()
                        value_124 = _Cell(value_123)
                        return value_122(value_124)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865), (state, capture0,))
                value_125 = _roots.keep(value_122(value_121))
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_116, value_117, value_118, value_119, value_126)
                _stmt_stack[-1].append(value_127)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l6455_93e9340ccf_36
                value_129 = _storage._copy_722c8d56560652(value_128, False)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("aborted")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("get")
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l6451_23659a32de_14
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                def value_136(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_137 = capture0.get()
                        value_138 = _Cell(value_137)
                        return value_136(value_138)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6), (state, capture0,))
                value_139 = _roots.keep(value_136(value_135))
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_130, value_131, value_132, value_133, value_140)
                _stmt_stack[-1].append(value_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l6455_93e9340ccf_36
                value_143 = _storage._copy_722c8d56560652(value_142, False)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("reason")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("get")
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l6451_23659a32de_14
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                def value_150(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_151 = capture0.get()
                        value_152 = _Cell(value_151)
                        return value_150(value_152)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf), (state, capture0,))
                value_153 = _roots.keep(value_150(value_149))
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_144, value_145, value_146, value_147, value_154)
                _stmt_stack[-1].append(value_155)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l6455_93e9340ccf_36
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("throwIfAborted")
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("value")
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l6451_23659a32de_14
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                def value_164(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_165 = capture0.get()
                        value_166 = _Cell(value_165)
                        return value_164(value_166)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab), (state, capture0,))
                value_167 = _roots.keep(value_164(value_163))
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_158, value_159, value_160, value_161, value_168)
                _stmt_stack[-1].append(value_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l6455_93e9340ccf_36
                value_171 = _storage._copy_722c8d56560652(value_170, False)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("onabort")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("get")
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l6451_23659a32de_14
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                def value_178(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_179 = capture0.get()
                        value_180 = _Cell(value_179)
                        return value_178(value_180)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916), (state, capture0,))
                value_181 = _roots.keep(value_178(value_177))
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_172, value_173, value_174, value_175, value_182)
                _stmt_stack[-1].append(value_183)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_184 = local_t2p_l6455_93e9340ccf_36
                value_185 = _storage._copy_722c8d56560652(value_184, False)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell("onabort")
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("set")
                _stmt_stack[-1].append(value_189)
                value_190 = local_t2p_l6447_ec92b47a82_0.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = local_t2p_l6451_23659a32de_14
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                def value_194(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_195 = capture0.get()
                        value_196 = _Cell(value_195)
                        value_197 = capture1.get()
                        value_198 = _Cell(value_197)
                        return value_194(value_196, value_198)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61), (state, capture0, capture1,))
                value_199 = _roots.keep(value_194(value_191, value_193))
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_186, value_187, value_188, value_189, value_200)
                _stmt_stack[-1].append(value_201)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_202 = None
                try:
                    value_204 = local_t2p_l6447_ec92b47a82_0.get()
                    _stmt_stack[-1].append(value_204)
                    if value_204 is None:
                        raise PortableFault(1, None)
                    value_205 = value_204.get()
                    _stmt_stack[-1].append(value_205)
                    value_203 = value_205
                except PortableFault as value_206:
                    value_202 = value_206
                    value_203 = None
                value_207 = local_t2p_l6451_23659a32de_14
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                def value_209(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_210 = capture0.get()
                        value_211 = _Cell(value_210)
                        return value_209(value_211)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d), (state, capture0,))
                value_212 = _roots.keep(value_209(value_208))
                if value_202 is not None:
                    raise value_202
                value_203._cell(7).value = value_212
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_213 = None
                try:
                    value_215 = local_t2p_l6447_ec92b47a82_0.get()
                    _stmt_stack[-1].append(value_215)
                    if value_215 is None:
                        raise PortableFault(1, None)
                    value_216 = value_215.get()
                    _stmt_stack[-1].append(value_216)
                    value_214 = value_216
                except PortableFault as value_217:
                    value_213 = value_217
                    value_214 = None
                value_218 = local_t2p_l6451_23659a32de_14
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                def value_220(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_221 = capture0.get()
                        value_222 = _Cell(value_221)
                        return value_220(value_222)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7), (state, capture0,))
                value_223 = _roots.keep(value_220(value_219))
                if value_213 is not None:
                    raise value_213
                value_214._cell(8).value = value_223
            except (_Return, _Thrown) as _stmt_error:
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
                value_224 = local_t2p_l6451_23659a32de_14
                _roots.operands[0].append(value_224)
                return value_224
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

_linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b = False
def fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b(state, local_t2p_l6457_efa1e420d1_0) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b"
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b = True
    with state._heap.frame(state, (local_t2p_l6457_efa1e420d1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6458_a2a0fbec7e_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l6458_a2a0fbec7e_1
                            value_4 = local_t2p_l6457_efa1e420d1_0.get()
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
                            _stmt_stack.append([])
                            try:
                                value_13 = None
                                try:
                                    value_15 = local_t2p_l6457_efa1e420d1_0.get()
                                    _stmt_stack[-1].append(value_15)
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                                    _stmt_stack[-1].append(value_17)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = local_t2p_l6458_a2a0fbec7e_1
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
                                    _stmt_stack[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_14 = value_23
                                except PortableFault as value_24:
                                    value_13 = value_24
                                    value_14 = None
                                with _roots.heap.scope_context:
                                    try:
                                        value_25 = _Vector([], 0)
                                        local_t2p_l6459_8541a426dc_25 = _roots.bind(_Cell(value_25))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_27 = _roots.keep(local_t2p_l6459_8541a426dc_25)
                                    value_28 = value_27
                                if value_13 is not None:
                                    raise value_13
                                value_14._cell(6).value = value_28
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = None
                                try:
                                    value_31 = local_t2p_l6457_efa1e420d1_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                    _stmt_stack[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l6458_a2a0fbec7e_1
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
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_30 = value_39
                                except PortableFault as value_40:
                                    value_29 = value_40
                                    value_30 = None
                                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                _stmt_stack[-1].append(value_41)
                                if value_29 is not None:
                                    raise value_29
                                value_30._cell(7).value = _storage._store_722c8d56560652(value_30._cell(7).value, value_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_42 = None
                                try:
                                    value_44 = local_t2p_l6457_efa1e420d1_0.get()
                                    _stmt_stack[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                    _stmt_stack[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l6458_a2a0fbec7e_1
                                    value_49 = value_48
                                    if math.isnan(value_49):
                                        value_49 = 0
                                    elif math.isinf(value_49):
                                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                    else:
                                        value_49 = int(value_49)
                                    value_50 = int(value_49) & ((1 << 64) - 1)
                                    if value_50 < 0 or value_50 >= len(value_47.cells):
                                        raise PortableFault(1, None)
                                    value_51 = value_47.cells[value_50].get()
                                    _stmt_stack[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_43 = value_52
                                except PortableFault as value_53:
                                    value_42 = value_53
                                    value_43 = None
                                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_54)
                                if value_42 is not None:
                                    raise value_42
                                value_43._cell(8).value = _storage._store_722c8d56560652(value_43._cell(8).value, value_54)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_55 = local_t2p_l6458_a2a0fbec7e_1
                                value_56 = value_55 + 1.0
                                local_t2p_l6458_a2a0fbec7e_1 = value_56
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
                value_57 = None
                try:
                    value_59 = local_t2p_l6457_efa1e420d1_0.get()
                    _stmt_stack[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _stmt_stack[-1].append(value_60)
                    value_58 = value_60
                except PortableFault as value_61:
                    value_57 = value_61
                    value_58 = None
                with _roots.heap.scope_context:
                    try:
                        value_62 = _Vector([], 0)
                        local_t2p_l6460_1f930e32f1_62 = _roots.bind(_Cell(value_62))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l6460_1f930e32f1_62)
                    value_65 = value_64
                if value_57 is not None:
                    raise value_57
                value_58._cell(1).value = value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = None
                try:
                    value_68 = local_t2p_l6457_efa1e420d1_0.get()
                    _stmt_stack[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                with _roots.heap.scope_context:
                    try:
                        value_71 = _Vector([], 0)
                        local_t2p_l6461_ba332a538a_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l6461_ba332a538a_71)
                    value_74 = value_73
                if value_66 is not None:
                    raise value_66
                value_67._cell(2).value = value_74
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a(state, local_t2p_l6462_783b6c91a8_0, local_t2p_l6463_8aa95d2f1b_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a = True
    with state._heap.frame(state, (local_t2p_l6462_783b6c91a8_0, local_t2p_l6463_8aa95d2f1b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6462_783b6c91a8_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6463_8aa95d2f1b_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150(state, local_t2p_l6464_eb8ce9e1f1_0, local_t2p_l6465_b7aa5645fe_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150 = True
    with state._heap.frame(state, (local_t2p_l6464_eb8ce9e1f1_0, local_t2p_l6465_b7aa5645fe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'AbortController': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17(state, local_t2p_l6466_abe44250e2_0, local_t2p_l6467_4ab6a02f82_1, local_t2p_l6468_c106151eda_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17"
    with state._heap.frame(state, (local_t2p_l6466_abe44250e2_0, local_t2p_l6467_4ab6a02f82_1, local_t2p_l6468_c106151eda_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6466_abe44250e2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l6469_52d83c1bc0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l6469_52d83c1bc0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6466_abe44250e2_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l6467_4ab6a02f82_1.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        value_14 = local_t2p_l6469_52d83c1bc0_6
                        value_15 = Type_t2p_rt_browser_abort_ts_Controller_1035__99c0f36544(value_13, value_14)
                        local_t2p_l6470_803217f0b9_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l6470_803217f0b9_15)
                    value_18 = value_17
                value_19 = value_11.capacity
                try:
                    value_11.cells.append(_Cell(value_18))
                    value_20 = len(value_11.cells)
                    value_11.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
                    if value_11.capacity != value_19:
                        value_11.owner = object()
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
                value_21 = local_t2p_l6467_4ab6a02f82_1.get()
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _roots.operands[0].append(value_22)
                return value_22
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04(state, local_t2p_l6471_2916d79e77_0, local_t2p_l6472_8cf126c46f_1, local_t2p_l6473_a5468aa1f3_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04"
    with state._heap.frame(state, (local_t2p_l6471_2916d79e77_0, local_t2p_l6472_8cf126c46f_1, local_t2p_l6473_a5468aa1f3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6471_2916d79e77_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6472_8cf126c46f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320(state, local_t2p_l6474_f125e3bfc6_0, local_t2p_l6475_a32d9f1cfa_1, local_t2p_l6476_3753b8db96_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320 = True
    with state._heap.frame(state, (local_t2p_l6474_f125e3bfc6_0, local_t2p_l6475_a32d9f1cfa_1, local_t2p_l6476_3753b8db96_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6474_f125e3bfc6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6475_a32d9f1cfa_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                local_t2p_l6477_8cccad2d86_11 = value_11
                _roots.scopes[-1].append(local_t2p_l6477_8cccad2d86_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l6477_8cccad2d86_11
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_17 = local_t2p_l6474_f125e3bfc6_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6477_8cccad2d86_11
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6474_f125e3bfc6_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6476_3753b8db96_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9(state, value_18, value_20, value_29)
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c(state, local_t2p_l6478_f6d1d51e72_0, local_t2p_l6479_61a33ac381_1, local_t2p_l6480_45b1fd2c49_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c"
    with state._heap.frame(state, (local_t2p_l6478_f6d1d51e72_0, local_t2p_l6479_61a33ac381_1, local_t2p_l6480_45b1fd2c49_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6478_f6d1d51e72_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6480_45b1fd2c49_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865(state, local_t2p_l6481_e8d9aa8d9d_0, local_t2p_l6482_08b294478d_1, local_t2p_l6483_05606bb492_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865 = True
    with state._heap.frame(state, (local_t2p_l6481_e8d9aa8d9d_0, local_t2p_l6482_08b294478d_1, local_t2p_l6483_05606bb492_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6481_e8d9aa8d9d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l6484_77e93202fc_6 = value_6
                _roots.scopes[-1].append(local_t2p_l6484_77e93202fc_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = None
                try:
                    value_10 = local_t2p_l6484_77e93202fc_6
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l6484_77e93202fc_6
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l6481_e8d9aa8d9d_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l6483_05606bb492_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                if value_13 is not None:
                    raise value_13
                value_14._cell(5).value = _storage._store_722c8d56560652(value_14._cell(5).value, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l6484_77e93202fc_6
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6(state, local_t2p_l6485_30737ed228_0, local_t2p_l6486_7bebc4b6b4_1, local_t2p_l6487_cf02ae708c_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6 = True
    with state._heap.frame(state, (local_t2p_l6485_30737ed228_0, local_t2p_l6486_7bebc4b6b4_1, local_t2p_l6487_cf02ae708c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6485_30737ed228_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6486_7bebc4b6b4_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf(state, local_t2p_l6488_453b925a86_0, local_t2p_l6489_aed169b01d_1, local_t2p_l6490_8b7e95dee0_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf"
    with state._heap.frame(state, (local_t2p_l6488_453b925a86_0, local_t2p_l6489_aed169b01d_1, local_t2p_l6490_8b7e95dee0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6488_453b925a86_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6489_aed169b01d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab(state, local_t2p_l6491_9ebcab9aac_0, local_t2p_l6492_d2ed868afe_1, local_t2p_l6493_2eae37dbf2_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab = True
    with state._heap.frame(state, (local_t2p_l6491_9ebcab9aac_0, local_t2p_l6492_d2ed868afe_1, local_t2p_l6493_2eae37dbf2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6491_9ebcab9aac_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6492_d2ed868afe_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6494_f75bec2064_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6494_f75bec2064_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6494_f75bec2064_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l6494_f75bec2064_9
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        raise _Thrown("_exception_722c8d56560652", value_17, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_18)
                raise _Return(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916(state, local_t2p_l6495_b297d3fd85_0, local_t2p_l6496_9dad4dc7c3_1, local_t2p_l6497_fbc2cbeba4_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916"
    with state._heap.frame(state, (local_t2p_l6495_b297d3fd85_0, local_t2p_l6496_9dad4dc7c3_1, local_t2p_l6497_fbc2cbeba4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6495_b297d3fd85_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6496_9dad4dc7c3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[7].get() if value_10._addressed & (1 << 7) else value_10._fields[7])
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38(state, local_t2p_l6498_5288e50974_0, local_t2p_l6499_a1772f2ae1_1, local_t2p_l6500_4da4dcbf62_2, local_t2p_l6501_d4d836b942_3, local_t2p_l6502_4435c1dfc1_4, local_t2p_l6503_56c868aba6_5):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38, unit_6ae9d39a37b1, unit_b33da46ed721, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38 = True
    with state._heap.frame(state, (local_t2p_l6498_5288e50974_0, local_t2p_l6499_a1772f2ae1_1, local_t2p_l6500_4da4dcbf62_2, local_t2p_l6501_d4d836b942_3, local_t2p_l6502_4435c1dfc1_4, local_t2p_l6503_56c868aba6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6499_a1772f2ae1_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6499_a1772f2ae1_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6503_56c868aba6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_11, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l6504_2273969472_19 = value_19
                _roots.scopes[-1].append(local_t2p_l6504_2273969472_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l6504_2273969472_19
                value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                value_23 = value_22 == 2
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l6504_2273969472_19
                    if value_25.tag != 2:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    value_27 = not (value_26)
                    value_24 = value_27
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l6498_5288e50974_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6503_56c868aba6_5.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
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
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_29, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61(state, local_t2p_l6505_60d6a56442_0, local_t2p_l6506_c2756ad14e_1, local_t2p_l6507_9b8ef28dda_2, local_t2p_l6508_4bc0603350_3):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_b33da46ed721, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61 = True
    with state._heap.frame(state, (local_t2p_l6505_60d6a56442_0, local_t2p_l6506_c2756ad14e_1, local_t2p_l6507_9b8ef28dda_2, local_t2p_l6508_4bc0603350_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6506_c2756ad14e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6507_9b8ef28dda_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l6509_644764e5f6_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6509_644764e5f6_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l6508_4bc0603350_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l6510_8f253158b7_15 = value_15
                _roots.scopes[-1].append(local_t2p_l6510_8f253158b7_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l6510_8f253158b7_15
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_19)
                value_21 = not (value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = None
                        try:
                            value_24 = local_t2p_l6509_644764e5f6_10
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_23 = value_25
                        except PortableFault as value_26:
                            value_22 = value_26
                            value_23 = None
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_27)
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(7).value = _storage._store_722c8d56560652(value_23._cell(7).value, value_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l6509_644764e5f6_10
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                        value_32 = value_31 != 0
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l6509_644764e5f6_10
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[3].get() if value_34._addressed & (1 << 3) else value_34._fields[3])
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("abort")
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l6509_644764e5f6_10
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = (value_39._fields[8].get() if value_39._addressed & (1 << 8) else value_39._fields[8])
                                _stmt_stack[-1].append(value_40)
                                value_41 = _storage._copy_722c8d56560652(value_40, False)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(False)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_36, value_37, value_42, value_43)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = None
                        try:
                            value_47 = local_t2p_l6509_644764e5f6_10
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _stmt_stack[-1].append(value_48)
                            value_46 = value_48
                        except PortableFault as value_49:
                            value_45 = value_49
                            value_46 = None
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_50)
                        if value_45 is not None:
                            raise value_45
                        value_46._cell(8).value = _storage._store_722c8d56560652(value_46._cell(8).value, value_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                    except (_Return, _Thrown) as _stmt_error:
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
                value_52 = None
                try:
                    value_54 = local_t2p_l6509_644764e5f6_10
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l6510_8f253158b7_15
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                if value_52 is not None:
                    raise value_52
                value_53._cell(7).value = _storage._store_722c8d56560652(value_53._cell(7).value, value_58)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l6509_644764e5f6_10
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = (value_60._fields[8].get() if value_60._addressed & (1 << 8) else value_60._fields[8])
                _stmt_stack[-1].append(value_61)
                value_62 = _storage._read_tag_722c8d56560652(value_61, _roots.operands[-1])
                value_63 = value_62 == 0
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = None
                        try:
                            value_66 = local_t2p_l6509_644764e5f6_10
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _stmt_stack[-1].append(value_67)
                            value_65 = value_67
                        except PortableFault as value_68:
                            value_64 = value_68
                            value_65 = None
                        value_69 = _Cell("")
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(1.0)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("function () { [native code] }")
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(False)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l6505_60d6a56442_0.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l6509_644764e5f6_10
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        def value_78(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_79 = capture0.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture1.get()
                                value_82 = _Cell(value_81)
                                return value_78(value_80, value_82)
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38), (state, capture0, capture1,))
                        value_83 = _roots.keep(value_78(value_75, value_77))
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_69, value_70, value_71, value_72, value_73, value_84)
                        _stmt_stack[-1].append(value_85)
                        if value_64 is not None:
                            raise value_64
                        value_65._cell(8).value = _storage._store_722c8d56560652(value_65._cell(8).value, value_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l6509_644764e5f6_10
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = (value_87._fields[3].get() if value_87._addressed & (1 << 3) else value_87._fields[3])
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("abort")
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l6509_644764e5f6_10
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = (value_92._fields[8].get() if value_92._addressed & (1 << 8) else value_92._fields[8])
                        _stmt_stack[-1].append(value_93)
                        value_94 = _storage._copy_722c8d56560652(value_93, False)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(False)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(False)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(False)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_89, value_90, value_95, value_96, value_97, value_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d(state, local_t2p_l6511_c3bfecc4f7_0, local_t2p_l6512_c989fb5b14_1, local_t2p_l6513_a0a8959731_2) -> bool:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d = True
    with state._heap.frame(state, (local_t2p_l6511_c3bfecc4f7_0, local_t2p_l6512_c989fb5b14_1, local_t2p_l6513_a0a8959731_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6514_8736a95228_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l6514_8736a95228_3
                            value_6 = local_t2p_l6511_c3bfecc4f7_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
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
                                value_15 = local_t2p_l6512_c989fb5b14_1.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _storage._copy_722c8d56560652(value_15, False)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l6511_c3bfecc4f7_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l6514_8736a95228_3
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
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_29)
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l6511_c3bfecc4f7_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l6514_8736a95228_3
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
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                                        return value_40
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
                                value_41 = local_t2p_l6514_8736a95228_3
                                value_42 = value_41 + 1.0
                                local_t2p_l6514_8736a95228_3 = value_42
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
                value_43 = local_t2p_l6513_a0a8959731_2.get()
                value_44 = value_43 + "Failed to read the 'signal' property from 'AddEventListenerOptions': Failed to convert value to 'AbortSignal'."
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_45)
                _stmt_stack[-1].append(value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7(state, local_t2p_l6515_f89b8bcc38_0, local_t2p_l6516_0fee957a4a_1, local_t2p_l6517_af8f700a50_2, local_t2p_l6518_88f3df5354_3, local_t2p_l6519_220ce08e9f_4, local_t2p_l6520_bb41b1859a_5, local_t2p_l6521_5cd6f7ed4e_6, local_t2p_l6522_36c9243cdf_7) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7 = True
    with state._heap.frame(state, (local_t2p_l6515_f89b8bcc38_0, local_t2p_l6516_0fee957a4a_1, local_t2p_l6517_af8f700a50_2, local_t2p_l6518_88f3df5354_3, local_t2p_l6519_220ce08e9f_4, local_t2p_l6520_bb41b1859a_5, local_t2p_l6521_5cd6f7ed4e_6, local_t2p_l6522_36c9243cdf_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6515_f89b8bcc38_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6516_0fee957a4a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l6523_425ce90d16_14 = value_14
                _roots.scopes[-1].append(local_t2p_l6523_425ce90d16_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l6523_425ce90d16_14
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                value_19 = not (value_18)
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l6517_af8f700a50_2.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l6518_88f3df5354_3.get()
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l6519_220ce08e9f_4.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6520_bb41b1859a_5.get()
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l6521_5cd6f7ed4e_6.get()
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l6522_36c9243cdf_7.get()
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_22, value_24, value_27, value_29, value_31, value_33)
                    value_20 = value_34
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l6523_425ce90d16_14
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        with _roots.heap.scope_context:
                            try:
                                value_39 = local_t2p_l6517_af8f700a50_2.get()
                                value_40 = local_t2p_l6518_88f3df5354_3.get()
                                value_41 = local_t2p_l6519_220ce08e9f_4.get()
                                value_42 = _storage._copy_722c8d56560652(value_41, False)
                                value_43 = local_t2p_l6520_bb41b1859a_5.get()
                                value_44 = Type_t2p_rt_browser_abort_ts_AbortBinding_706_73b3de16dc(value_39, value_40, value_42, value_43)
                                local_t2p_l6524_c07c613ec7_44 = _roots.bind(_Cell(value_44))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = _roots.keep(local_t2p_l6524_c07c613ec7_44)
                            value_47 = value_46
                        value_48 = value_38.capacity
                        try:
                            value_38.cells.append(_Cell(value_47))
                            value_49 = len(value_38.cells)
                            value_38.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                            if value_38.capacity != value_48:
                                value_38.owner = object()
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
            return None
        except _Return as returned:
            return returned.value
