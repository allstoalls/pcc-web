# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_abort_ts_AbortBinding_706_73b3de16dc(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s41626f727442696e64696e675f373036"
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
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s5369676e616c5f383335"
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
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s436f6e74726f6c6c65725f31303335"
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
    "Source record: t2p_u7432705f72745f62726f777365725f61626f72745f7473_s4a7342726f7773657241626f72745f31313131"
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
def fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033"
    global _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2_2f5406a576_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l2_2f5406a576_2
                            value_5 = local_t2p_l0_f2d30b3280_0.get()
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
                                value_14 = local_t2p_l1_135d58562b_1.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l0_f2d30b3280_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l2_2f5406a576_2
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
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_15, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l0_f2d30b3280_0.get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = local_t2p_l2_2f5406a576_2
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
                                value_36 = local_t2p_l2_2f5406a576_2
                                value_37 = value_36 + 1.0
                                local_t2p_l2_2f5406a576_2 = value_37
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
                value_38 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_38)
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
                value_40 = local_t2p_l0_f2d30b3280_0.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = 0.0
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_46 = value_43.cells[value_45].get()
                _roots.operands[0].append(value_46)
                return value_46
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
def fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7"
    global _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5_b0cb50bf84_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l5_b0cb50bf84_2
                            value_5 = local_t2p_l3_4724bf89c3_0.get()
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
                                value_14 = local_t2p_l4_683efe3e44_1.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l3_4724bf89c3_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l5_b0cb50bf84_2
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
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_15, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l3_4724bf89c3_0.get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = local_t2p_l5_b0cb50bf84_2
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
                                value_36 = local_t2p_l5_b0cb50bf84_2
                                value_37 = value_36 + 1.0
                                local_t2p_l5_b0cb50bf84_2 = value_37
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
                value_38 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_38)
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
                value_40 = local_t2p_l3_4724bf89c3_0.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = 0.0
                if math.isnan(value_44):
                    value_44 = 0
                elif math.isinf(value_44):
                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                else:
                    value_44 = int(value_44)
                value_45 = int(value_44) & ((1 << 64) - 1)
                if value_45 < 0 or value_45 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_46 = value_43.cells[value_45].get()
                _roots.operands[0].append(value_46)
                return value_46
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
def fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, local_t2p_l6_67104717c4_0):
    "Generated function: fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa"
    global _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa, unit_232313f05355, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6_67104717c4_0.get()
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
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l7_cf2c831fd4_16 = value_16
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7_cf2c831fd4_16
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l8_73d7c64049_24 = value_24
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = local_t2p_l6_67104717c4_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = len(value_29.cells)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        value_32 = float(value_31)
                        with _roots.heap.scope_context:
                            try:
                                value_33 = local_t2p_l6_67104717c4_0.get()
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                value_37 = len(value_36.cells)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                value_39 = float(value_38)
                                value_40 = _Cell(value_39)
                                value_41 = _Vector([value_40], 1)
                                local_t2p_l9_48b1474cb7_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l9_48b1474cb7_41)
                            value_44 = value_43
                        value_45 = local_t2p_l7_cf2c831fd4_16
                        value_46 = local_t2p_l8_73d7c64049_24
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_47)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = _Vector([], 0)
                                local_t2p_l10_bfb1783f2d_48 = _roots.bind(_Cell(value_48))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = _roots.keep(local_t2p_l10_bfb1783f2d_48)
                            value_51 = value_50
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _roots.keep(Type_t2p_rt_browser_abort_ts_Signal_835____251e088370(value_32, value_44, value_45, value_46, False, value_47, value_51, value_52, value_53))
                        local_t2p_l11_3de17e38ad_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l11_3de17e38ad_54)
                    value_57 = value_56
                local_t2p_l12_ce5cecb714_57 = value_57
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l7_cf2c831fd4_16
                value_60 = value_59.tag
                value_61 = value_60 == 7
                if value_61:
                    try:
                        value_62 = None
                        try:
                            value_64 = local_t2p_l7_cf2c831fd4_16
                            if value_64.tag != 7:
                                raise PortableFault(1, None)
                            value_65 = value_64._read(0)
                            if value_65 is None:
                                raise PortableFault(1, None)
                            value_66 = value_65.get()
                            value_63 = value_66
                        except PortableFault as value_67:
                            value_62 = value_67
                            value_63 = None
                        if value_62 is not None:
                            raise value_62
                        value_63._cell(9).value = True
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
                value_68 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l12_ce5cecb714_57
                value_73 = value_71.capacity
                try:
                    value_71.cells.append(_Cell(value_72))
                    value_74 = len(value_71.cells)
                    value_71.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                    if value_71.capacity != value_73:
                        value_71.owner = object()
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
                value_75 = local_t2p_l12_ce5cecb714_57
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

_linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e = False
def fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e"
    global _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14_1e0578a88a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 0
                if value_5:
                    value_7 = local_t2p_l13_7c5e0b83ce_0.get()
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
                    value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_12, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_6 = value_15
                else:
                    value_16 = local_t2p_l14_1e0578a88a_1.get()
                    _stmt_stack[-1].append(value_16)
                    value_6 = value_16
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
def fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319"
    global _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319, unit_232313f05355, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_combined_2549____0bd11f9319 = True
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l17_abcbcd630c_2 = "Failed to execute 'any' on 'AbortSignal': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l16_0ee134e0ea_1.get()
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
                        value_10 = local_t2p_l17_abcbcd630c_2
                        value_11 = value_10 + "1 argument required, but only 0 present."
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_12)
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
                value_14 = local_t2p_l16_0ee134e0ea_1.get()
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
                value_19 = value_18.tag
                value_20 = value_19 != 7
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l17_abcbcd630c_2
                        value_22 = value_21 + "The provided value cannot be converted to a sequence."
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_23)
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
                value_25 = local_t2p_l16_0ee134e0ea_1.get()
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
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l17_abcbcd630c_2
                value_32 = value_31 + "The object must have a callable @@iterator property."
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStartAt_282900____a415f7756e(state, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l18_8601e4b9fd_34 = value_34
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_36 = _Vector([], 0)
                        local_t2p_l19_4c1a73dcb3_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l19_4c1a73dcb3_36)
                    value_39 = value_38
                local_t2p_l20_414de710bd_39 = _roots.bind(_Cell(value_39))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l18_8601e4b9fd_34
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_42, value_43)
                local_t2p_l21_5df930dc86_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l21_5df930dc86_44
                        value_47 = value_46 >= 0.0
                        value_48 = value_47
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_48:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l18_8601e4b9fd_34
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l21_5df930dc86_44
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_50, value_52)
                                _stmt_stack[-1].append(value_53)
                                local_t2p_l22_ac72df1520_53 = _roots.bind(_Cell(value_53))
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l23_70c7383ef8_54 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l24_80c640f929_55 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_57 = local_t2p_l24_80c640f929_55
                                            value_58 = local_t2p_l15_c11a0aeb31_0.get()
                                            if value_58 is None:
                                                raise PortableFault(1, None)
                                            value_59 = value_58.get()
                                            value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                                            if value_60 is None:
                                                raise PortableFault(1, None)
                                            value_61 = value_60.get()
                                            value_62 = len(value_61.cells)
                                            value_63 = int(value_62) & ((1 << 64) - 1)
                                            value_64 = float(value_63)
                                            value_65 = value_57 < value_64
                                            value_66 = value_65
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_66:
                                            break
                                        try:
                                            def value_67():
                                                nonlocal local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_44, local_t2p_l23_70c7383ef8_54, local_t2p_l24_80c640f929_55
                                                with _roots.heap.statement_context:
                                                    value_68 = local_t2p_l22_ac72df1520_53.get()
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = local_t2p_l15_c11a0aeb31_0.get()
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
                                                    value_74 = local_t2p_l24_80c640f929_55
                                                    value_75 = value_74
                                                    if math.isnan(value_75):
                                                        value_75 = 0
                                                    elif math.isinf(value_75):
                                                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                                    else:
                                                        value_75 = int(value_75)
                                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                                    if value_76 < 0 or value_76 >= len(value_73.cells):
                                                        raise PortableFault(1, None)
                                                    value_77 = value_73.cells[value_76].get()
                                                    _stmt_stack[-1].append(value_77)
                                                    if value_77 is None:
                                                        raise PortableFault(1, None)
                                                    value_78 = value_77.get()
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = (value_78._fields[2].get() if value_78._addressed & (1 << 2) else value_78._fields[2])
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_69, value_80)
                                                    if value_81:
                                                        with _roots.heap.statement_context:
                                                            value_82 = local_t2p_l20_414de710bd_39.get()
                                                            _stmt_stack[-1].append(value_82)
                                                            if value_82 is None:
                                                                raise PortableFault(1, None)
                                                            value_83 = value_82.get()
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = local_t2p_l15_c11a0aeb31_0.get()
                                                            _stmt_stack[-1].append(value_84)
                                                            if value_84 is None:
                                                                raise PortableFault(1, None)
                                                            value_85 = value_84.get()
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                                                            _stmt_stack[-1].append(value_86)
                                                            if value_86 is None:
                                                                raise PortableFault(1, None)
                                                            value_87 = value_86.get()
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = local_t2p_l24_80c640f929_55
                                                            value_89 = value_88
                                                            if math.isnan(value_89):
                                                                value_89 = 0
                                                            elif math.isinf(value_89):
                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                            else:
                                                                value_89 = int(value_89)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            if value_90 < 0 or value_90 >= len(value_87.cells):
                                                                raise PortableFault(1, None)
                                                            value_91 = value_87.cells[value_90].get()
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = value_83.capacity
                                                            try:
                                                                value_83.cells.append(_Cell(value_91))
                                                                value_93 = len(value_83.cells)
                                                                value_83.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                                                                if value_83.capacity != value_92:
                                                                    value_83.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        try:
                                                            local_t2p_l23_70c7383ef8_54 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_67()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_44, local_t2p_l23_70c7383ef8_54, local_t2p_l24_80c640f929_55
                                                try:
                                                    value_95 = local_t2p_l24_80c640f929_55
                                                    value_96 = value_95 + 1.0
                                                    local_t2p_l24_80c640f929_55 = value_96
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_94()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l23_70c7383ef8_54
                                value_98 = not (value_97)
                                if value_98:
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = local_t2p_l18_8601e4b9fd_34
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_100)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_102 = local_t2p_l17_abcbcd630c_2
                                        value_103 = value_102 + "Failed to convert value to 'AbortSignal'."
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_104)
                                        _stmt_stack[-1].append(value_105)
                                        _roots.operands[0].append(value_105)
                                        return value_105
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_106 = local_t2p_l18_8601e4b9fd_34
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l21_5df930dc86_44
                                value_109 = value_108 + 1.0
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_107, value_110)
                                local_t2p_l21_5df930dc86_44 = value_111
                            except (_Return, _Thrown) as _stmt_error:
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
                value_112 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_113)
                _stmt_stack[-1].append(value_114)
                local_t2p_l25_e68f9c066f_114 = _roots.bind(_Cell(value_114))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_116 = None
                try:
                    value_118 = local_t2p_l25_e68f9c066f_114.get()
                    _stmt_stack[-1].append(value_118)
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _stmt_stack[-1].append(value_119)
                    value_117 = value_119
                except PortableFault as value_120:
                    value_116 = value_120
                    value_117 = None
                with _roots.heap.scope_context:
                    try:
                        value_121 = _Vector([], 0)
                        local_t2p_l26_3953cfda15_121 = _roots.bind(_Cell(value_121))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_123 = _roots.keep(local_t2p_l26_3953cfda15_121)
                    value_124 = value_123
                if value_116 is not None:
                    raise value_116
                value_117._cell(1).value = value_124
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l27_bbe1d21ecf_124 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_126 = local_t2p_l27_bbe1d21ecf_124
                            value_127 = local_t2p_l20_414de710bd_39.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_134 = local_t2p_l20_414de710bd_39.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_136 = local_t2p_l27_bbe1d21ecf_124
                                    value_137 = value_136
                                    if math.isnan(value_137):
                                        value_137 = 0
                                    elif math.isinf(value_137):
                                        value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                    else:
                                        value_137 = int(value_137)
                                    value_138 = int(value_137) & ((1 << 64) - 1)
                                    if value_138 < 0 or value_138 >= len(value_135.cells):
                                        raise PortableFault(1, None)
                                    value_139 = value_135.cells[value_138].get()
                                    local_t2p_l28_fa5f01525c_139 = _roots.bind(_Cell(value_139))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_141 = local_t2p_l28_fa5f01525c_139.get()
                                    _stmt_stack[-1].append(value_141)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = (value_142._fields[4].get() if value_142._addressed & (1 << 4) else value_142._fields[4])
                                    if value_143:
                                        def value_144():
                                            nonlocal local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_44, local_t2p_l27_bbe1d21ecf_124
                                            try:
                                                value_145 = None
                                                try:
                                                    value_147 = local_t2p_l25_e68f9c066f_114.get()
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    value_146 = value_148
                                                except PortableFault as value_149:
                                                    value_145 = value_149
                                                    value_146 = None
                                                if value_145 is not None:
                                                    raise value_145
                                                value_146._cell(4).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_150 = None
                                                try:
                                                    value_152 = local_t2p_l25_e68f9c066f_114.get()
                                                    if value_152 is None:
                                                        raise PortableFault(1, None)
                                                    value_153 = value_152.get()
                                                    value_151 = value_153
                                                except PortableFault as value_154:
                                                    value_150 = value_154
                                                    value_151 = None
                                                value_155 = local_t2p_l28_fa5f01525c_139.get()
                                                if value_155 is None:
                                                    raise PortableFault(1, None)
                                                value_156 = value_155.get()
                                                value_157 = (value_156._fields[5].get() if value_156._addressed & (1 << 5) else value_156._fields[5])
                                                if value_150 is not None:
                                                    raise value_150
                                                value_151._cell(5).value = value_157
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_158 = None
                                                try:
                                                    value_160 = local_t2p_l25_e68f9c066f_114.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    if value_160 is None:
                                                        raise PortableFault(1, None)
                                                    value_161 = value_160.get()
                                                    _stmt_stack[-1].append(value_161)
                                                    value_159 = value_161
                                                except PortableFault as value_162:
                                                    value_158 = value_162
                                                    value_159 = None
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_163 = _Vector([], 0)
                                                        local_t2p_l29_4c5d1997b2_163 = _roots.bind(_Cell(value_163))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_165 = _roots.keep(local_t2p_l29_4c5d1997b2_163)
                                                    value_166 = value_165
                                                if value_158 is not None:
                                                    raise value_158
                                                value_159._cell(1).value = value_166
                                            _stmt_stack.append([])
                                            try:
                                                value_167 = local_t2p_l25_e68f9c066f_114.get()
                                                _stmt_stack[-1].append(value_167)
                                                if value_167 is None:
                                                    raise PortableFault(1, None)
                                                value_168 = value_167.get()
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = (value_168._fields[2].get() if value_168._addressed & (1 << 2) else value_168._fields[2])
                                                _stmt_stack[-1].append(value_169)
                                                _roots.operands[0].append(value_169)
                                                return (value_169,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_144()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l30_f4b3324412_169 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_171 = local_t2p_l30_f4b3324412_169
                                                value_172 = local_t2p_l28_fa5f01525c_139.get()
                                                if value_172 is None:
                                                    raise PortableFault(1, None)
                                                value_173 = value_172.get()
                                                value_174 = (value_173._fields[1].get() if value_173._addressed & (1 << 1) else value_173._fields[1])
                                                if value_174 is None:
                                                    raise PortableFault(1, None)
                                                value_175 = value_174.get()
                                                value_176 = len(value_175.cells)
                                                value_177 = int(value_176) & ((1 << 64) - 1)
                                                value_178 = float(value_177)
                                                value_179 = value_171 < value_178
                                                value_180 = value_179
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_180:
                                                break
                                            try:
                                                def value_181():
                                                    nonlocal local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_44, local_t2p_l27_bbe1d21ecf_124, local_t2p_l30_f4b3324412_169
                                                    try:
                                                        value_182 = local_t2p_l28_fa5f01525c_139.get()
                                                        if value_182 is None:
                                                            raise PortableFault(1, None)
                                                        value_183 = value_182.get()
                                                        value_184 = (value_183._fields[1].get() if value_183._addressed & (1 << 1) else value_183._fields[1])
                                                        if value_184 is None:
                                                            raise PortableFault(1, None)
                                                        value_185 = value_184.get()
                                                        value_186 = local_t2p_l30_f4b3324412_169
                                                        value_187 = value_186
                                                        if math.isnan(value_187):
                                                            value_187 = 0
                                                        elif math.isinf(value_187):
                                                            value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                                        else:
                                                            value_187 = int(value_187)
                                                        value_188 = int(value_187) & ((1 << 64) - 1)
                                                        if value_188 < 0 or value_188 >= len(value_185.cells):
                                                            raise PortableFault(1, None)
                                                        value_189 = value_185.cells[value_188].get()
                                                        local_t2p_l31_c45a39a612_189 = value_189
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l32_adacdc6612_190 = False
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l33_2273933e52_191 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_193 = local_t2p_l33_2273933e52_191
                                                                    value_194 = local_t2p_l25_e68f9c066f_114.get()
                                                                    if value_194 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_195 = value_194.get()
                                                                    value_196 = (value_195._fields[1].get() if value_195._addressed & (1 << 1) else value_195._fields[1])
                                                                    if value_196 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_197 = value_196.get()
                                                                    value_198 = len(value_197.cells)
                                                                    value_199 = int(value_198) & ((1 << 64) - 1)
                                                                    value_200 = float(value_199)
                                                                    value_201 = value_193 < value_200
                                                                    value_202 = value_201
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_202:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_203 = local_t2p_l25_e68f9c066f_114.get()
                                                                        _stmt_stack[-1].append(value_203)
                                                                        if value_203 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_204 = value_203.get()
                                                                        _stmt_stack[-1].append(value_204)
                                                                        value_205 = (value_204._fields[1].get() if value_204._addressed & (1 << 1) else value_204._fields[1])
                                                                        _stmt_stack[-1].append(value_205)
                                                                        if value_205 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_206 = value_205.get()
                                                                        _stmt_stack[-1].append(value_206)
                                                                        value_207 = local_t2p_l33_2273933e52_191
                                                                        value_208 = value_207
                                                                        if math.isnan(value_208):
                                                                            value_208 = 0
                                                                        elif math.isinf(value_208):
                                                                            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                                                                        else:
                                                                            value_208 = int(value_208)
                                                                        value_209 = int(value_208) & ((1 << 64) - 1)
                                                                        if value_209 < 0 or value_209 >= len(value_206.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_210 = value_206.cells[value_209].get()
                                                                        value_211 = local_t2p_l31_c45a39a612_189
                                                                        value_212 = value_210 == value_211
                                                                        if value_212:
                                                                            try:
                                                                                local_t2p_l32_adacdc6612_190 = True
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
                                                                        value_213 = local_t2p_l33_2273933e52_191
                                                                        value_214 = value_213 + 1.0
                                                                        local_t2p_l33_2273933e52_191 = value_214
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
                                                        value_215 = local_t2p_l32_adacdc6612_190
                                                        value_216 = not (value_215)
                                                        if value_216:
                                                            with _roots.heap.statement_context:
                                                                value_217 = local_t2p_l25_e68f9c066f_114.get()
                                                                _stmt_stack[-1].append(value_217)
                                                                if value_217 is None:
                                                                    raise PortableFault(1, None)
                                                                value_218 = value_217.get()
                                                                _stmt_stack[-1].append(value_218)
                                                                value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                                                                _stmt_stack[-1].append(value_219)
                                                                if value_219 is None:
                                                                    raise PortableFault(1, None)
                                                                value_220 = value_219.get()
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = local_t2p_l31_c45a39a612_189
                                                                value_222 = value_220.capacity
                                                                try:
                                                                    value_220.cells.append(_Cell(value_221))
                                                                    value_223 = len(value_220.cells)
                                                                    value_220.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                                                                    if value_220.capacity != value_222:
                                                                        value_220.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                value_181()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_224():
                                                    nonlocal local_t2p_l17_abcbcd630c_2, local_t2p_l21_5df930dc86_44, local_t2p_l27_bbe1d21ecf_124, local_t2p_l30_f4b3324412_169
                                                    try:
                                                        value_225 = local_t2p_l30_f4b3324412_169
                                                        value_226 = value_225 + 1.0
                                                        local_t2p_l30_f4b3324412_169 = value_226
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_224()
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
                                value_227 = local_t2p_l27_bbe1d21ecf_124
                                value_228 = value_227 + 1.0
                                local_t2p_l27_bbe1d21ecf_124 = value_228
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
                value_229 = local_t2p_l25_e68f9c066f_114.get()
                if value_229 is None:
                    raise PortableFault(1, None)
                value_230 = value_229.get()
                value_231 = (value_230._fields[2].get() if value_230._addressed & (1 << 2) else value_230._fields[2])
                _roots.operands[0].append(value_231)
                return value_231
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
def fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9"
    global _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9 = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l37_91a9f6584d_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l37_91a9f6584d_4)
                    value_7 = value_6
                local_t2p_l38_1ba6fabe56_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                    value_9 = local_t2p_l35_b2aa569bbd_1.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    local_t2p_l39_f5e4bdac94_11 = value_11
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l39_f5e4bdac94_11
                            value_14 = local_t2p_l34_ff37ecc8ca_0.get()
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
                                    value_23 = local_t2p_l34_ff37ecc8ca_0.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    value_27 = local_t2p_l39_f5e4bdac94_11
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
                                    local_t2p_l40_8779ef86a9_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l40_8779ef86a9_30.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l39_f5e4bdac94_11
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
                                        local_t2p_l41_2e65edf862_35 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_37 = local_t2p_l41_2e65edf862_35
                                                value_38 = local_t2p_l40_8779ef86a9_30.get()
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
                                                    nonlocal local_t2p_l39_f5e4bdac94_11, local_t2p_l41_2e65edf862_35
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l40_8779ef86a9_30.get()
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
                                                        value_52 = local_t2p_l41_2e65edf862_35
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
                                                        value_56 = local_t2p_l35_b2aa569bbd_1.get()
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
                                                                    value_62 = local_t2p_l40_8779ef86a9_30.get()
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
                                                                    value_67 = local_t2p_l40_8779ef86a9_30.get()
                                                                    if value_67 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_68 = value_67.get()
                                                                    value_66 = value_68
                                                                except PortableFault as value_69:
                                                                    value_65 = value_69
                                                                    value_66 = None
                                                                value_70 = local_t2p_l36_817f2a98e4_2.get()
                                                                if value_65 is not None:
                                                                    raise value_65
                                                                value_66._cell(5).value = value_70
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_71 = None
                                                                try:
                                                                    value_73 = local_t2p_l40_8779ef86a9_30.get()
                                                                    _stmt_stack[-1].append(value_73)
                                                                    if value_73 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_74 = value_73.get()
                                                                    _stmt_stack[-1].append(value_74)
                                                                    value_72 = value_74
                                                                except PortableFault as value_75:
                                                                    value_71 = value_75
                                                                    value_72 = None
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_76 = _Vector([], 0)
                                                                        local_t2p_l42_cf6373f4d7_76 = _roots.bind(_Cell(value_76))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_78 = _roots.keep(local_t2p_l42_cf6373f4d7_76)
                                                                    value_79 = value_78
                                                                if value_71 is not None:
                                                                    raise value_71
                                                                value_72._cell(1).value = value_79
                                                            with _roots.heap.statement_context:
                                                                value_80 = local_t2p_l38_1ba6fabe56_7.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                if value_80 is None:
                                                                    raise PortableFault(1, None)
                                                                value_81 = value_80.get()
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = local_t2p_l40_8779ef86a9_30.get()
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = value_81.capacity
                                                                try:
                                                                    value_81.cells.append(_Cell(value_82))
                                                                    value_84 = len(value_81.cells)
                                                                    value_81.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                                                                    if value_81.capacity != value_83:
                                                                        value_81.owner = object()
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
                                                def value_85():
                                                    nonlocal local_t2p_l39_f5e4bdac94_11, local_t2p_l41_2e65edf862_35
                                                    try:
                                                        value_86 = local_t2p_l41_2e65edf862_35
                                                        value_87 = value_86 + 1.0
                                                        local_t2p_l41_2e65edf862_35 = value_87
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_85()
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
                                value_88 = local_t2p_l39_f5e4bdac94_11
                                value_89 = value_88 + 1.0
                                local_t2p_l39_f5e4bdac94_11 = value_89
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
                value_90 = local_t2p_l34_ff37ecc8ca_0.get()
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                local_t2p_l43_afdf41e8b9_92 = value_92
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_92)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l44_98e87f3811_93 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_95 = local_t2p_l44_98e87f3811_93
                            value_96 = local_t2p_l38_1ba6fabe56_7.get()
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = len(value_97.cells)
                            value_99 = int(value_98) & ((1 << 64) - 1)
                            value_100 = float(value_99)
                            value_101 = value_95 < value_100
                            value_102 = value_101
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_102:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_103 = local_t2p_l38_1ba6fabe56_7.get()
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.get()
                                    value_105 = local_t2p_l44_98e87f3811_93
                                    value_106 = value_105
                                    if math.isnan(value_106):
                                        value_106 = 0
                                    elif math.isinf(value_106):
                                        value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                    else:
                                        value_106 = int(value_106)
                                    value_107 = int(value_106) & ((1 << 64) - 1)
                                    if value_107 < 0 or value_107 >= len(value_104.cells):
                                        raise PortableFault(1, None)
                                    value_108 = value_104.cells[value_107].get()
                                    local_t2p_l45_43479e4ff3_108 = _roots.bind(_Cell(value_108))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l46_1d7e83e9bb_109 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_111 = local_t2p_l46_1d7e83e9bb_109
                                                value_112 = local_t2p_l45_43479e4ff3_108.get()
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112.get()
                                                value_114 = (value_113._fields[6].get() if value_113._addressed & (1 << 6) else value_113._fields[6])
                                                if value_114 is None:
                                                    raise PortableFault(1, None)
                                                value_115 = value_114.get()
                                                value_116 = len(value_115.cells)
                                                value_117 = int(value_116) & ((1 << 64) - 1)
                                                value_118 = float(value_117)
                                                value_119 = value_111 < value_118
                                                value_120 = value_119
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_120:
                                                break
                                            try:
                                                def value_121():
                                                    nonlocal local_t2p_l44_98e87f3811_93, local_t2p_l46_1d7e83e9bb_109
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_122 = local_t2p_l45_43479e4ff3_108.get()
                                                            if value_122 is None:
                                                                raise PortableFault(1, None)
                                                            value_123 = value_122.get()
                                                            value_124 = (value_123._fields[6].get() if value_123._addressed & (1 << 6) else value_123._fields[6])
                                                            if value_124 is None:
                                                                raise PortableFault(1, None)
                                                            value_125 = value_124.get()
                                                            value_126 = local_t2p_l46_1d7e83e9bb_109
                                                            value_127 = value_126
                                                            if math.isnan(value_127):
                                                                value_127 = 0
                                                            elif math.isinf(value_127):
                                                                value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                                            else:
                                                                value_127 = int(value_127)
                                                            value_128 = int(value_127) & ((1 << 64) - 1)
                                                            if value_128 < 0 or value_128 >= len(value_125.cells):
                                                                raise PortableFault(1, None)
                                                            value_129 = value_125.cells[value_128].get()
                                                            local_t2p_l47_e24738c294_129 = value_129
                                                            _roots.scopes[-1].append(local_t2p_l47_e24738c294_129)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_131 = local_t2p_l47_e24738c294_129
                                                            if value_131 is None:
                                                                raise PortableFault(1, None)
                                                            value_132 = value_131.get()
                                                            _stmt_stack[-1].append(value_132)
                                                            value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = _Cell(value_133)
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = local_t2p_l47_e24738c294_129
                                                            if value_135 is None:
                                                                raise PortableFault(1, None)
                                                            value_136 = value_135.get()
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = (value_136._fields[1].get() if value_136._addressed & (1 << 1) else value_136._fields[1])
                                                            value_138 = _Cell(value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = local_t2p_l47_e24738c294_129
                                                            if value_139 is None:
                                                                raise PortableFault(1, None)
                                                            value_140 = value_139.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = (value_140._fields[2].get() if value_140._addressed & (1 << 2) else value_140._fields[2])
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = _Cell(value_141)
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = local_t2p_l47_e24738c294_129
                                                            if value_143 is None:
                                                                raise PortableFault(1, None)
                                                            value_144 = value_143.get()
                                                            _stmt_stack[-1].append(value_144)
                                                            value_145 = (value_144._fields[3].get() if value_144._addressed & (1 << 3) else value_144._fields[3])
                                                            value_146 = _Cell(value_145)
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_134, value_138, value_142, value_146)
                                                value_121()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_148():
                                                    nonlocal local_t2p_l44_98e87f3811_93, local_t2p_l46_1d7e83e9bb_109
                                                    try:
                                                        value_149 = local_t2p_l46_1d7e83e9bb_109
                                                        value_150 = value_149 + 1.0
                                                        local_t2p_l46_1d7e83e9bb_109 = value_150
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_148()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_151 = None
                                    try:
                                        value_153 = local_t2p_l45_43479e4ff3_108.get()
                                        _stmt_stack[-1].append(value_153)
                                        if value_153 is None:
                                            raise PortableFault(1, None)
                                        value_154 = value_153.get()
                                        _stmt_stack[-1].append(value_154)
                                        value_152 = value_154
                                    except PortableFault as value_155:
                                        value_151 = value_155
                                        value_152 = None
                                    with _roots.heap.scope_context:
                                        try:
                                            value_156 = _Vector([], 0)
                                            local_t2p_l48_6e13c3f6c3_156 = _roots.bind(_Cell(value_156))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_158 = _roots.keep(local_t2p_l48_6e13c3f6c3_156)
                                        value_159 = value_158
                                    if value_151 is not None:
                                        raise value_151
                                    value_152._cell(6).value = value_159
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_160 = local_t2p_l43_afdf41e8b9_92
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell("Event")
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell("abort")
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell(False)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(False)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(False)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(True)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_161, value_162, value_163, value_164, value_165, value_166, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    local_t2p_l49_dfa465f779_168 = value_168
                                    _roots.scopes[-1].append(local_t2p_l49_dfa465f779_168)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_170 = local_t2p_l43_afdf41e8b9_92
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = (value_171._fields[6].get() if value_171._addressed & (1 << 6) else value_171._fields[6])
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l45_43479e4ff3_108.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = local_t2p_l49_dfa465f779_168
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    def value_177(capture0, capture1):
                                        def invoke():
                                            return fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a(state, capture0, capture1)
                                        def clone():
                                            value_178 = capture0.get()
                                            value_179 = _Cell(value_178)
                                            value_180 = capture1.get()
                                            value_181 = _Cell(value_180)
                                            return value_177(value_179, value_181)
                                        return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a), (state, capture0, capture1,))
                                    value_182 = _roots.keep(value_177(value_174, value_176))
                                    if value_172 is None:
                                        raise PortableFault(1, None)
                                    value_183 = value_172.invoke(value_182)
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_184 = local_t2p_l44_98e87f3811_93
                                value_185 = value_184 + 1.0
                                local_t2p_l44_98e87f3811_93 = value_185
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
                value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_186)
                _roots.operands[0].append(value_186)
                return value_186
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4(state, local_t2p_l50_a93244f920_0):
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4"
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_4_73dee9eaf4 = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l50_a93244f920_0.get()
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l51_495981ac44_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l51_495981ac44_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l52_4223434bf1_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = _roots.keep(local_t2p_l52_4223434bf1_7)
                            value_10 = value_9
                        value_11 = _roots.keep(Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d1c6604184(value_2, value_6, value_10))
                        local_t2p_l53_5fc9cb59f5_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l53_5fc9cb59f5_11)
                    value_14 = value_13
                local_t2p_l54_0591951947_14 = value_14
                _roots.scopes[-1].append(local_t2p_l54_0591951947_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l50_a93244f920_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                local_t2p_l55_88de113ff7_18 = value_18
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l55_88de113ff7_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("AbortController")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_21, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l56_3eec12e389_24 = value_24
                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l55_88de113ff7_18
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("AbortController")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l57_b6d032597d_30 = value_30
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l55_88de113ff7_18
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l58_6c79e4146d_36 = value_36
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_39 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l59_1390630493_39 = value_39
                _roots.scopes[-1].append(local_t2p_l59_1390630493_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l56_3eec12e389_24
                value_42 = value_41.tag
                value_43 = value_42 == 7
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = None
                        try:
                            value_46 = local_t2p_l56_3eec12e389_24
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
                        value_50 = _Cell("AbortController")
                        _stmt_stack[-1].append(value_50)
                        def value_51():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_51()
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150), (state, ))
                        value_52 = _roots.keep(value_51())
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l54_0591951947_14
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
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l59_1390630493_39
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_50, value_53, value_60, value_64])
                        _stmt_stack[-1].append(value_65)
                        if value_44 is not None:
                            raise value_44
                        value_45._cell(5).value = _storage._store_1ace6f09ebc9cd(value_45._cell(5).value, value_65)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l57_b6d032597d_30
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("AbortController.prototype")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("signal")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("get")
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l54_0591951947_14
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        return value_73(value_75)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04), (state, capture0,))
                value_76 = _roots.keep(value_73(value_72))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_67, value_68, value_69, value_70, value_77)
                _stmt_stack[-1].append(value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l57_b6d032597d_30
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("AbortController.prototype")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("abort")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("value")
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l54_0591951947_14
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        return value_86(value_88)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320), (state, capture0,))
                value_89 = _roots.keep(value_86(value_85))
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_80, value_81, value_82, value_83, value_90)
                _stmt_stack[-1].append(value_91)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = local_t2p_l55_88de113ff7_18
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(False)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_93, value_94, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("AbortSignal.constructor")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("any")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("value")
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l54_0591951947_14
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                def value_103(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_104 = capture0.get()
                        value_105 = _Cell(value_104)
                        return value_103(value_105)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c), (state, capture0,))
                value_106 = _roots.keep(value_103(value_102))
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_97, value_98, value_99, value_100, value_107)
                _stmt_stack[-1].append(value_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l55_88de113ff7_18
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("AbortSignal")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(False)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_110, value_111, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("AbortSignal.constructor")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("abort")
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("value")
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l54_0591951947_14
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                def value_120(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_121 = capture0.get()
                        value_122 = _Cell(value_121)
                        return value_120(value_122)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865), (state, capture0,))
                value_123 = _roots.keep(value_120(value_119))
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_114, value_115, value_116, value_117, value_124)
                _stmt_stack[-1].append(value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_126 = local_t2p_l58_6c79e4146d_36
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("aborted")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("get")
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l54_0591951947_14
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                def value_133(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_134 = capture0.get()
                        value_135 = _Cell(value_134)
                        return value_133(value_135)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6), (state, capture0,))
                value_136 = _roots.keep(value_133(value_132))
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_127, value_128, value_129, value_130, value_137)
                _stmt_stack[-1].append(value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = local_t2p_l58_6c79e4146d_36
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("reason")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell("get")
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l54_0591951947_14
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                def value_146(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_147 = capture0.get()
                        value_148 = _Cell(value_147)
                        return value_146(value_148)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf), (state, capture0,))
                value_149 = _roots.keep(value_146(value_145))
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_140, value_141, value_142, value_143, value_150)
                _stmt_stack[-1].append(value_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_152 = local_t2p_l58_6c79e4146d_36
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("throwIfAborted")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("value")
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l54_0591951947_14
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                def value_159(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_160 = capture0.get()
                        value_161 = _Cell(value_160)
                        return value_159(value_161)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab), (state, capture0,))
                value_162 = _roots.keep(value_159(value_158))
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_153, value_154, value_155, value_156, value_163)
                _stmt_stack[-1].append(value_164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = local_t2p_l58_6c79e4146d_36
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("onabort")
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell("get")
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l54_0591951947_14
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                def value_172(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_173 = capture0.get()
                        value_174 = _Cell(value_173)
                        return value_172(value_174)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916), (state, capture0,))
                value_175 = _roots.keep(value_172(value_171))
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_166, value_167, value_168, value_169, value_176)
                _stmt_stack[-1].append(value_177)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = local_t2p_l58_6c79e4146d_36
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("AbortSignal.prototype")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("onabort")
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("set")
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l54_0591951947_14
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                def value_187(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_188 = capture0.get()
                        value_189 = _Cell(value_188)
                        value_190 = capture1.get()
                        value_191 = _Cell(value_190)
                        return value_187(value_189, value_191)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61), (state, capture0, capture1,))
                value_192 = _roots.keep(value_187(value_184, value_186))
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_179, value_180, value_181, value_182, value_193)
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
            _stmt_stack.append([])
            try:
                value_195 = None
                try:
                    value_197 = local_t2p_l50_a93244f920_0.get()
                    _stmt_stack[-1].append(value_197)
                    if value_197 is None:
                        raise PortableFault(1, None)
                    value_198 = value_197.get()
                    _stmt_stack[-1].append(value_198)
                    value_196 = value_198
                except PortableFault as value_199:
                    value_195 = value_199
                    value_196 = None
                value_200 = local_t2p_l54_0591951947_14
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                def value_202(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_203 = capture0.get()
                        value_204 = _Cell(value_203)
                        return value_202(value_204)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d), (state, capture0,))
                value_205 = _roots.keep(value_202(value_201))
                if value_195 is not None:
                    raise value_195
                value_196._cell(7).value = value_205
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_206 = None
                try:
                    value_208 = local_t2p_l50_a93244f920_0.get()
                    _stmt_stack[-1].append(value_208)
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208.get()
                    _stmt_stack[-1].append(value_209)
                    value_207 = value_209
                except PortableFault as value_210:
                    value_206 = value_210
                    value_207 = None
                value_211 = local_t2p_l54_0591951947_14
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                def value_213(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_214 = capture0.get()
                        value_215 = _Cell(value_214)
                        return value_213(value_215)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7), (state, capture0,))
                value_216 = _roots.keep(value_213(value_212))
                if value_206 is not None:
                    raise value_206
                value_207._cell(8).value = value_216
            except (_Return, _Thrown) as _stmt_error:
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
                value_217 = local_t2p_l54_0591951947_14
                _roots.operands[0].append(value_217)
                return value_217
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
def fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b(state, local_t2p_l60_9f8a8b22eb_0) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b"
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_ee4077f98b = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l61_2f58a2b6a6_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l61_2f58a2b6a6_1
                            value_4 = local_t2p_l60_9f8a8b22eb_0.get()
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
                                    value_15 = local_t2p_l60_9f8a8b22eb_0.get()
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
                                    value_19 = local_t2p_l61_2f58a2b6a6_1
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
                                        local_t2p_l62_b3013a9588_25 = _roots.bind(_Cell(value_25))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_27 = _roots.keep(local_t2p_l62_b3013a9588_25)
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
                                    value_31 = local_t2p_l60_9f8a8b22eb_0.get()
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
                                    value_35 = local_t2p_l61_2f58a2b6a6_1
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
                                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                _stmt_stack[-1].append(value_41)
                                if value_29 is not None:
                                    raise value_29
                                value_30._cell(7).value = value_41
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_44 = local_t2p_l60_9f8a8b22eb_0.get()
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
                                    value_48 = local_t2p_l61_2f58a2b6a6_1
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
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_54)
                                if value_42 is not None:
                                    raise value_42
                                value_43._cell(8).value = value_54
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_55 = local_t2p_l61_2f58a2b6a6_1
                                value_56 = value_55 + 1.0
                                local_t2p_l61_2f58a2b6a6_1 = value_56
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
                    value_59 = local_t2p_l60_9f8a8b22eb_0.get()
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
                        local_t2p_l63_db453540ac_62 = _roots.bind(_Cell(value_62))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = _roots.keep(local_t2p_l63_db453540ac_62)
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
                    value_68 = local_t2p_l60_9f8a8b22eb_0.get()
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
                        local_t2p_l64_adcd6ff785_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l64_adcd6ff785_71)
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_47_970601513a = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l65_f9c133897b_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l66_5e235f308e_1.get()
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
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150(state, local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_52_79a2bf3150 = True
    with state._heap.frame(state, (local_t2p_l67_c324e1f797_0, local_t2p_l68_7c1e8a52bd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'AbortController': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_c252ecac17"
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l69_b7c6e616fa_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l72_8a8b358134_6 = value_6
                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l69_b7c6e616fa_0.get()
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
                        value_12 = local_t2p_l70_df915044d4_1.get()
                        value_13 = local_t2p_l72_8a8b358134_6
                        value_14 = Type_t2p_rt_browser_abort_ts_Controller_1035__99c0f36544(value_12, value_13)
                        local_t2p_l73_0c46b7f83c_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l73_0c46b7f83c_14)
                    value_17 = value_16
                value_18 = value_11.capacity
                try:
                    value_11.cells.append(_Cell(value_17))
                    value_19 = len(value_11.cells)
                    value_11.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_11.capacity != value_18:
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
                value_20 = local_t2p_l70_df915044d4_1.get()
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_57_1365a6ce04"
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
                value_8 = fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, value_5, value_7)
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
                value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_bf67166320 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l78_74f2c69a00_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_abort_ts_controller_1447__e925dce7c7(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                local_t2p_l80_57d75c6e32_10 = value_10
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l80_57d75c6e32_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l80_57d75c6e32_10
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l79_e582939d8a_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_browser_abort_ts_abortGroup_3890__388ffac7b9(state, value_17, value_19, value_28)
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_e24888be9c"
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1, local_t2p_l83_8862fa430a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l83_8862fa430a_2.get()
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_63_711c156865 = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_abort_ts_freshSignal_1707_c93bd4ddaa(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l87_b8501ed3b0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_6)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_10 = local_t2p_l87_b8501ed3b0_6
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
                    value_15 = local_t2p_l87_b8501ed3b0_6
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l86_e42fdd540d_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_abort_ts_reasonValue_2198_427e13f71e(state, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                if value_13 is not None:
                    raise value_13
                value_14._cell(5).value = value_25
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l87_b8501ed3b0_6
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                _roots.operands[0].append(value_28)
                return value_28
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_65_abd2bed5f6 = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, local_t2p_l90_7eadb0def4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l88_53a4f681e3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l89_8ab40717a2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf(state, local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_67_52b39e10bf"
    with state._heap.frame(state, (local_t2p_l91_73f9084c56_0, local_t2p_l92_887e886a3b_1, local_t2p_l93_bae8f70828_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l91_73f9084c56_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l92_887e886a3b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_68_9e0dfc49ab = True
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l95_83189293b8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l97_710aa6b62f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l97_710aa6b62f_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l97_710aa6b62f_8
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                        _stmt_stack[-1].append(value_15)
                        raise _Thrown("_exception_e18b50ad06c684", value_15, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_16)
                raise _Return(value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_70_ca8ac0e916"
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l99_92f082e013_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[7].get() if value_9._addressed & (1 << 7) else value_9._fields[7])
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

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38 = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, local_t2p_l105_94afa48e74_4, local_t2p_l106_ce297db04e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l106_ce297db04e_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_10, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l107_4e12ac27c8_17 = value_17
                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l107_4e12ac27c8_17
                value_20 = value_19.tag
                value_21 = value_20 == 2
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l107_4e12ac27c8_17
                    if value_23.tag != 2:
                        raise PortableFault(1, None)
                    value_24 = value_23._read(0)
                    value_25 = not (value_24)
                    value_22 = value_25
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l106_ce297db04e_5.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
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
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_27, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_72_5c380c6f61 = True
    with state._heap.frame(state, (local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2, local_t2p_l111_90fcc95819_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l109_9cb708f1bd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l110_ea352cdc7a_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l112_d2555c70f0_9 = value_9
                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l111_90fcc95819_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l113_2af19f2002_14 = value_14
                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l113_2af19f2002_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_17)
                value_19 = not (value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l112_d2555c70f0_9
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_21 = value_23
                        except PortableFault as value_24:
                            value_20 = value_24
                            value_21 = None
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_25)
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(7).value = value_25
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l112_d2555c70f0_9
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                        _stmt_stack[-1].append(value_28)
                        value_29 = value_28.tag
                        value_30 = value_29 != 0
                        if value_30:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l112_d2555c70f0_9
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("abort")
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l112_d2555c70f0_9
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[8].get() if value_37._addressed & (1 << 8) else value_37._fields[8])
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(False)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_34, value_35, value_39, value_40)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = None
                        try:
                            value_44 = local_t2p_l112_d2555c70f0_9
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            _stmt_stack[-1].append(value_45)
                            value_43 = value_45
                        except PortableFault as value_46:
                            value_42 = value_46
                            value_43 = None
                        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_47)
                        if value_42 is not None:
                            raise value_42
                        value_43._cell(8).value = value_47
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_48)
                        _roots.operands[0].append(value_48)
                        return value_48
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = None
                try:
                    value_51 = local_t2p_l112_d2555c70f0_9
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_50 = value_52
                except PortableFault as value_53:
                    value_49 = value_53
                    value_50 = None
                value_54 = local_t2p_l113_2af19f2002_14
                if value_49 is not None:
                    raise value_49
                value_50._cell(7).value = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l112_d2555c70f0_9
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[8].get() if value_56._addressed & (1 << 8) else value_56._fields[8])
                _stmt_stack[-1].append(value_57)
                value_58 = value_57.tag
                value_59 = value_58 == 0
                if value_59:
                    _stmt_stack.append([])
                    try:
                        value_60 = None
                        try:
                            value_62 = local_t2p_l112_d2555c70f0_9
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            _stmt_stack[-1].append(value_63)
                            value_61 = value_63
                        except PortableFault as value_64:
                            value_60 = value_64
                            value_61 = None
                        value_65 = _Cell("")
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(1.0)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("function () { [native code] }")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(False)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(True)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l108_d9cd7b3475_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l112_d2555c70f0_9
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        def value_74(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_75 = capture0.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture1.get()
                                value_78 = _Cell(value_77)
                                return value_74(value_76, value_78)
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_76_a0ac7bcf38), (state, capture0, capture1,))
                        value_79 = _roots.keep(value_74(value_71, value_73))
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_65, value_66, value_67, value_68, value_69, value_80)
                        _stmt_stack[-1].append(value_81)
                        if value_60 is not None:
                            raise value_60
                        value_61._cell(8).value = value_81
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l112_d2555c70f0_9
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("abort")
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l112_d2555c70f0_9
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = (value_88._fields[8].get() if value_88._addressed & (1 << 8) else value_88._fields[8])
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(False)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(False)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(False)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_85, value_86, value_90, value_91, value_92, value_93)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2) -> bool:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_80_c0a43e435d = True
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l117_eddef7ff3e_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l117_eddef7ff3e_3
                            value_6 = local_t2p_l114_c1b047f1d0_0.get()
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
                                value_15 = local_t2p_l115_7d3eede67d_1.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l114_c1b047f1d0_0.get()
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
                                value_21 = local_t2p_l117_eddef7ff3e_3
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
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_16, value_27)
                                if value_28:
                                    try:
                                        value_29 = local_t2p_l114_c1b047f1d0_0.get()
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = (value_30._fields[2].get() if value_30._addressed & (1 << 2) else value_30._fields[2])
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = local_t2p_l117_eddef7ff3e_3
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
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                                        return value_38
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
                                value_39 = local_t2p_l117_eddef7ff3e_3
                                value_40 = value_39 + 1.0
                                local_t2p_l117_eddef7ff3e_3 = value_40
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
                value_41 = local_t2p_l116_1b5eaeac14_2.get()
                value_42 = value_41 + "Failed to read the 'signal' property from 'AddEventListenerOptions': Failed to convert value to 'AbortSignal'."
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_43)
                _stmt_stack[-1].append(value_44)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_83_f7580307f7 = True
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, local_t2p_l122_6062ad4e09_4, local_t2p_l123_b768544202_5, local_t2p_l124_90f030d837_6, local_t2p_l125_dfc203f750_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l119_ee62bc8e3f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_abort_ts_signal_1211____87f48b2033(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l126_a538c967b7_13 = value_13
                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l126_a538c967b7_13
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                value_18 = not (value_17)
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l120_83e9545801_2.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l121_e79894b9e9_3.get()
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l122_6062ad4e09_4.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l123_b768544202_5.get()
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l124_90f030d837_6.get()
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l125_dfc203f750_7.get()
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_21, value_23, value_25, value_27, value_29, value_31)
                    value_19 = value_32
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l126_a538c967b7_13
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            try:
                                value_37 = local_t2p_l120_83e9545801_2.get()
                                value_38 = local_t2p_l121_e79894b9e9_3.get()
                                value_39 = local_t2p_l122_6062ad4e09_4.get()
                                value_40 = local_t2p_l123_b768544202_5.get()
                                value_41 = Type_t2p_rt_browser_abort_ts_AbortBinding_706_73b3de16dc(value_37, value_38, value_39, value_40)
                                local_t2p_l127_ca7e0756c7_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l127_ca7e0756c7_41)
                            value_44 = value_43
                        value_45 = value_36.capacity
                        try:
                            value_36.cells.append(_Cell(value_44))
                            value_46 = len(value_36.cells)
                            value_36.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                            if value_36.capacity != value_45:
                                value_36.owner = object()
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
