# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_ports_ts_Port_1072____0c5be5118c(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s506f72745f31303732"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(1)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(2)

    @property
    def _slot_peer_2ffc1d0638(self):
        return self._cell(3)

    @property
    def _slot_closed_c3eefb58d7(self):
        return self._cell(4)

    @property
    def _slot_enabled_fb9cf75606(self):
        return self._cell(5)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(6)

    @property
    def _slot_wrappers_d42192f34f(self):
        return self._cell(7)

class Type_t2p_rt_browser_ports_ts_Channel_1247____0d49b55fb7(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s4368616e6e656c5f31323437"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_first_a7937b64b8(self):
        return self._cell(1)

    @property
    def _slot_second_16367aacb6(self):
        return self._cell(2)

class Type_t2p_rt_browser_ports_ts_Packet_1331____cdca034404(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s5061636b65745f31333331"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_port_f8d397a33f(self):
        return self._cell(0)

    @property
    def _slot_snapshot_16a0eeb079(self):
        return self._cell(1)

class Type_t2p_rt_browser_ports_ts_Message_1407____a9dd176f53(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s4d6573736167655f31343037"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(2)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(3)

class Type_t2p_rt_browser_ports_ts_JsBrowserPorts_1_0500b0cd48(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f706f7274735f7473_s4a7342726f77736572506f7274735f31383135"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(1)

    @property
    def _slot_channels_61ffa9c8c7(self):
        return self._cell(2)

    @property
    def _slot_messages_f5cccfb737(self):
        return self._cell(3)

    @property
    def _slot_queue_00b109cf11(self):
        return self._cell(4)

    @property
    def _slot_retired_5b720147b6(self):
        return self._cell(5)

    @property
    def _slot_running_c071cf5f5e(self):
        return self._cell(6)

_linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e = False
def fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_port_1989____50b907789e"
    global _linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_port_1989____50b907789e = True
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
                                value_14 = local_t2p_l1_135d58562b_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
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
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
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
                                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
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
                value_40 = local_t2p_l1_135d58562b_0.get()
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

_linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661 = False
def fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661"
    global _linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l6_67104717c4_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l6_67104717c4_2
                            value_5 = local_t2p_l4_683efe3e44_0.get()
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
                                value_14 = local_t2p_l4_683efe3e44_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l6_67104717c4_2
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
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l5_b0cb50bf84_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_24, value_26)
                                if value_27:
                                    try:
                                        value_28 = local_t2p_l4_683efe3e44_0.get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = local_t2p_l6_67104717c4_2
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
                                value_36 = local_t2p_l6_67104717c4_2
                                value_37 = value_36 + 1.0
                                local_t2p_l6_67104717c4_2 = value_37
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
                value_40 = local_t2p_l4_683efe3e44_0.get()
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

_linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09 = False
def fn_t2p_rt_browser_ports_ts_message_2451____99495fea09(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_message_2451____99495fea09"
    global _linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_ports_ts_message_2451____99495fea09 = True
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
                            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l8_73d7c64049_1.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9.tag != 7:
                                raise PortableFault(1, None)
                            value_10 = value_9._read(0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd.get()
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
            try:
                value_29 = state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = 0.0
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32].get()
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8 = False
def fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, local_t2p_l10_bfb1783f2d_0) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_open_2716____07880016e8"
    global _linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_ports_ts_open_2716____07880016e8 = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: browser port owner is retired")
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

_linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b = False
def fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b(state, local_t2p_l11_3de17e38ad_0):
    "Generated function: fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b"
    global _linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b, unit_232313f05355, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11_3de17e38ad_0.get()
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
                value_8 = _Cell("MessagePort")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(13, [])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l12_ce5cecb714_16 = value_16
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l12_ce5cecb714_16
                value_19 = value_18.tag
                value_20 = value_19 == 7
                if value_20:
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l12_ce5cecb714_16
                            if value_23.tag != 7:
                                raise PortableFault(1, None)
                            value_24 = value_23._read(0)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_22 = value_25
                        except PortableFault as value_26:
                            value_21 = value_26
                            value_22 = None
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(9).value = True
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
                        value_27 = local_t2p_l12_ce5cecb714_16
                        value_28 = local_t2p_l11_3de17e38ad_0.get()
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12_ce5cecb714_16
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l11_3de17e38ad_0.get()
                        _stmt_stack[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                        _stmt_stack[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = len(value_38.cells)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        value_41 = float(value_40)
                        value_42 = -(1.0)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _roots.keep(_Vector([value_44, value_46], 2))
                                local_t2p_l13_7c5e0b83ce_47 = _roots.bind(_Cell(value_47))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = _roots.keep(local_t2p_l13_7c5e0b83ce_47)
                            value_50 = value_49
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _roots.keep(_Vector([value_52, value_54], 2))
                                local_t2p_l14_1e0578a88a_55 = _roots.bind(_Cell(value_55))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = _roots.keep(local_t2p_l14_1e0578a88a_55)
                            value_58 = value_57
                        value_59 = _roots.keep(Type_t2p_rt_browser_ports_ts_Port_1072____0c5be5118c(value_27, value_34, value_41, value_42, False, False, value_50, value_58))
                        local_t2p_l15_c11a0aeb31_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l15_c11a0aeb31_59)
                    value_62 = value_61
                local_t2p_l16_0ee134e0ea_62 = value_62
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l11_3de17e38ad_0.get()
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
                value_68 = local_t2p_l16_0ee134e0ea_62
                value_69 = value_67.capacity
                try:
                    value_67.cells.append(_Cell(value_68))
                    value_70 = len(value_67.cells)
                    value_67.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                    if value_67.capacity != value_69:
                        value_67.owner = object()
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
                value_71 = local_t2p_l16_0ee134e0ea_62
                _roots.operands[0].append(value_71)
                return value_71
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

_linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965 = False
def fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965(state, local_t2p_l17_abcbcd630c_0) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965"
    global _linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965, unit_8e554d95005e
    if not _linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965 = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                value_5 = not (value_4)
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l17_abcbcd630c_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    value_10 = not (value_9)
                    value_6 = value_10
                if value_6:
                    try:
                        value_11 = None
                        try:
                            value_13 = local_t2p_l17_abcbcd630c_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_12 = value_14
                        except PortableFault as value_15:
                            value_11 = value_15
                            value_12 = None
                        if value_11 is not None:
                            raise value_11
                        value_12._cell(5).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6"
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l19_4c1a73dcb3_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                if value_5:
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
                value_6 = None
                try:
                    value_8 = local_t2p_l19_4c1a73dcb3_1.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(4).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l19_4c1a73dcb3_1.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                if value_11 is not None:
                    raise value_11
                value_12._cell(5).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l19_4c1a73dcb3_1.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                value_19 = value_18 >= 0.0
                if value_19:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l18_8601e4b9fd_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = local_t2p_l19_4c1a73dcb3_1.get()
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                            value_29 = value_28
                            if math.isnan(value_29):
                                value_29 = 0
                            elif math.isinf(value_29):
                                value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                            else:
                                value_29 = int(value_29)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            if value_30 < 0 or value_30 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_31 = value_25.cells[value_30].get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_21 = value_32
                        except PortableFault as value_33:
                            value_20 = value_33
                            value_21 = None
                        value_34 = -(1.0)
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(3).value = value_34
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
                value_35 = None
                try:
                    value_37 = local_t2p_l19_4c1a73dcb3_1.get()
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = -(1.0)
                if value_35 is not None:
                    raise value_35
                value_36._cell(3).value = value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_41 = _Vector([], 0)
                        local_t2p_l20_414de710bd_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l20_414de710bd_41)
                    value_44 = value_43
                local_t2p_l21_5df930dc86_44 = value_44
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22_ac72df1520_45 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_47 = local_t2p_l22_ac72df1520_45
                            value_48 = local_t2p_l18_8601e4b9fd_0.get()
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_47 < value_54
                            value_56 = value_55
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l18_8601e4b9fd_0.get()
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = (value_58._fields[4].get() if value_58._addressed & (1 << 4) else value_58._fields[4])
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = local_t2p_l22_ac72df1520_45
                                value_62 = value_61
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_60.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_60.cells[value_63].get()
                                _stmt_stack[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                                value_67 = local_t2p_l19_4c1a73dcb3_1.get()
                                _stmt_stack[-1].append(value_67)
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                value_70 = value_66 != value_69
                                if value_70:
                                    with _roots.heap.statement_context:
                                        value_71 = local_t2p_l21_5df930dc86_44
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l18_8601e4b9fd_0.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l22_ac72df1520_45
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
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_72.capacity
                                        try:
                                            value_72.cells.append(_Cell(value_80))
                                            value_82 = len(value_72.cells)
                                            value_72.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                            if value_72.capacity != value_81:
                                                value_72.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_83 = local_t2p_l22_ac72df1520_45
                                value_84 = value_83 + 1.0
                                local_t2p_l22_ac72df1520_45 = value_84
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
                value_85 = None
                try:
                    value_87 = local_t2p_l18_8601e4b9fd_0.get()
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    value_86 = value_88
                except PortableFault as value_89:
                    value_85 = value_89
                    value_86 = None
                value_90 = local_t2p_l21_5df930dc86_44
                if value_85 is not None:
                    raise value_85
                value_86._cell(4).value = value_90
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb = False
def fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb"
    global _linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25_e68f9c066f_2.get()
                value_6 = value_5 == 0.0
                if value_6:
                    value_7 = "message"
                else:
                    value_7 = "messageerror"
                local_t2p_l27_bbe1d21ecf_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l26_3953cfda15_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_9.tag
                value_11 = value_10 != 7
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = None
                        try:
                            value_14 = local_t2p_l24_80c640f929_1.get()
                            _stmt_stack[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_13 = value_17
                        except PortableFault as value_18:
                            value_12 = value_18
                            value_13 = None
                        value_19 = local_t2p_l25_e68f9c066f_2.get()
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_22)
                        if value_12 is not None:
                            raise value_12
                        if value_21 < 0 or value_21 >= len(value_13.cells):
                            raise PortableFault(1, None)
                        value_13.cells[value_21].value = value_22
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l24_80c640f929_1.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[7].get() if value_24._addressed & (1 << 7) else value_24._fields[7])
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l25_e68f9c066f_2.get()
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
                        _stmt_stack[-1].append(value_30)
                        value_31 = value_30.tag
                        value_32 = value_31 != 0
                        if value_32:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l24_80c640f929_1.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l27_bbe1d21ecf_7
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l24_80c640f929_1.get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l25_e68f9c066f_2.get()
                                value_44 = value_43
                                if math.isnan(value_44):
                                    value_44 = 0
                                elif math.isinf(value_44):
                                    value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                else:
                                    value_44 = int(value_44)
                                value_45 = int(value_44) & ((1 << 64) - 1)
                                if value_45 < 0 or value_45 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_46 = value_42.cells[value_45].get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_36, value_38, value_47, value_48)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = None
                        try:
                            value_52 = local_t2p_l24_80c640f929_1.get()
                            _stmt_stack[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = (value_53._fields[7].get() if value_53._addressed & (1 << 7) else value_53._fields[7])
                            _stmt_stack[-1].append(value_54)
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            _stmt_stack[-1].append(value_55)
                            value_51 = value_55
                        except PortableFault as value_56:
                            value_50 = value_56
                            value_51 = None
                        value_57 = local_t2p_l25_e68f9c066f_2.get()
                        value_58 = value_57
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_60)
                        if value_50 is not None:
                            raise value_50
                        if value_59 < 0 or value_59 >= len(value_51.cells):
                            raise PortableFault(1, None)
                        value_51.cells[value_59].value = value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = None
                try:
                    value_63 = local_t2p_l24_80c640f929_1.get()
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    value_65 = (value_64._fields[6].get() if value_64._addressed & (1 << 6) else value_64._fields[6])
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    value_62 = value_66
                except PortableFault as value_67:
                    value_61 = value_67
                    value_62 = None
                value_68 = local_t2p_l25_e68f9c066f_2.get()
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                value_71 = local_t2p_l26_3953cfda15_3.get()
                if value_61 is not None:
                    raise value_61
                if value_70 < 0 or value_70 >= len(value_62.cells):
                    raise PortableFault(1, None)
                value_62.cells[value_70].value = value_71
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_72)
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[7].get() if value_73._addressed & (1 << 7) else value_73._fields[7])
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l25_e68f9c066f_2.get()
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
                _stmt_stack[-1].append(value_79)
                value_80 = value_79.tag
                value_81 = value_80 == 0
                if value_81:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_82 = local_t2p_l23_70c7383ef8_0.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = local_t2p_l24_80c640f929_1.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l25_e68f9c066f_2.get()
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625(state, value_83, value_85, value_87)
                            _stmt_stack[-1].append(value_88)
                            local_t2p_l28_fa5f01525c_88 = value_88
                            _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_88)
                        except (_Return, _Thrown) as _stmt_error:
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
                                value_92 = local_t2p_l24_80c640f929_1.get()
                                if value_92 is None:
                                    raise PortableFault(1, None)
                                value_93 = value_92.get()
                                value_94 = (value_93._fields[7].get() if value_93._addressed & (1 << 7) else value_93._fields[7])
                                if value_94 is None:
                                    raise PortableFault(1, None)
                                value_95 = value_94.get()
                                value_91 = value_95
                            except PortableFault as value_96:
                                value_90 = value_96
                                value_91 = None
                            value_97 = local_t2p_l25_e68f9c066f_2.get()
                            value_98 = value_97
                            if math.isnan(value_98):
                                value_98 = 0
                            elif math.isinf(value_98):
                                value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                            else:
                                value_98 = int(value_98)
                            value_99 = int(value_98) & ((1 << 64) - 1)
                            value_100 = local_t2p_l28_fa5f01525c_88
                            if value_90 is not None:
                                raise value_90
                            if value_99 < 0 or value_99 >= len(value_91.cells):
                                raise PortableFault(1, None)
                            value_91.cells[value_99].value = value_100
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_101 = local_t2p_l24_80c640f929_1.get()
                            _stmt_stack[-1].append(value_101)
                            if value_101 is None:
                                raise PortableFault(1, None)
                            value_102 = value_101.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l27_bbe1d21ecf_7
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l28_fa5f01525c_88
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(False)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(False)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(False)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_104, value_106, value_108, value_109, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l25_e68f9c066f_2.get()
                value_114 = value_113 == 0.0
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l24_80c640f929_1.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965(state, value_116)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625"
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserHandler_5d75ca8625 = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("function () { [native code] }")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l30_f4b3324412_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l31_c45a39a612_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_15(value_17, value_19, value_21)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_15(value_10, value_12, value_14))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_4, value_5, value_6, value_7, value_8, value_23)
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

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641(state, local_t2p_l32_adacdc6612_0):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641"
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserPorts_4_619baf2641 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l32_adacdc6612_0.get()
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l33_2273933e52_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l33_2273933e52_3)
                            value_6 = value_5
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l34_ff37ecc8ca_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = _roots.keep(local_t2p_l34_ff37ecc8ca_7)
                            value_10 = value_9
                        value_11 = _roots.keep(_WeakMap(state._heap))
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l35_b2aa569bbd_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l35_b2aa569bbd_12)
                            value_15 = value_14
                        value_16 = _roots.keep(Type_t2p_rt_browser_ports_ts_JsBrowserPorts_1_0500b0cd48(value_2, value_6, value_10, value_11, value_15, False, False))
                        local_t2p_l36_817f2a98e4_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l36_817f2a98e4_16)
                    value_19 = value_18
                local_t2p_l37_91a9f6584d_19 = value_19
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l32_adacdc6612_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                local_t2p_l38_1ba6fabe56_23 = value_23
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_23)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l38_1ba6fabe56_23
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("MessageChannel")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l39_f5e4bdac94_29 = value_29
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = _Cell("MessageChannel")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l40_8779ef86a9_32 = value_32
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l39_f5e4bdac94_29
                value_35 = value_34.tag
                value_36 = value_35 == 7
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = None
                        try:
                            value_39 = local_t2p_l39_f5e4bdac94_29
                            if value_39.tag != 7:
                                raise PortableFault(1, None)
                            value_40 = value_39._read(0)
                            _stmt_stack[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_38 = value_41
                        except PortableFault as value_42:
                            value_37 = value_42
                            value_38 = None
                        value_43 = _Cell("MessageChannel")
                        _stmt_stack[-1].append(value_43)
                        def value_44():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_44()
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285), (state, ))
                        value_45 = _roots.keep(value_44())
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l37_91a9f6584d_19
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        def value_49(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_50 = capture0.get()
                                value_51 = _Cell(value_50)
                                return value_49(value_51)
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff), (state, capture0,))
                        value_52 = _roots.keep(value_49(value_48))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l40_8779ef86a9_32
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[2].get() if value_55._addressed & (1 << 2) else value_55._fields[2])
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_43, value_46, value_53, value_57])
                        _stmt_stack[-1].append(value_58)
                        if value_37 is not None:
                            raise value_37
                        value_38._cell(5).value = _storage._store_1ace6f09ebc9cd(value_38._cell(5).value, value_58)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l38_1ba6fabe56_23
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("MessageChannel")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_60, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l41_2e65edf862_63 = value_63
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l38_1ba6fabe56_23
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("MessagePort")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_66, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l42_cf6373f4d7_69 = value_69
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l38_1ba6fabe56_23
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("MessagePort")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(False)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_72, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l43_afdf41e8b9_75 = value_75
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = _Cell("MessagePort")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_eb6345e9da(state, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l44_98e87f3811_78 = value_78
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l43_afdf41e8b9_75
                value_81 = value_80.tag
                value_82 = value_81 == 7
                if value_82:
                    _stmt_stack.append([])
                    try:
                        value_83 = None
                        try:
                            value_85 = local_t2p_l43_afdf41e8b9_75
                            if value_85.tag != 7:
                                raise PortableFault(1, None)
                            value_86 = value_85._read(0)
                            _stmt_stack[-1].append(value_86)
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            _stmt_stack[-1].append(value_87)
                            value_84 = value_87
                        except PortableFault as value_88:
                            value_83 = value_88
                            value_84 = None
                        value_89 = _Cell("MessagePort")
                        _stmt_stack[-1].append(value_89)
                        def value_90():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_90()
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca), (state, ))
                        value_91 = _roots.keep(value_90())
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        def value_93():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_93()
                            return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d), (state, ))
                        value_94 = _roots.keep(value_93())
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l44_98e87f3811_78
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(10, [value_89, value_92, value_95, value_99])
                        _stmt_stack[-1].append(value_100)
                        if value_83 is not None:
                            raise value_83
                        value_84._cell(5).value = _storage._store_1ace6f09ebc9cd(value_84._cell(5).value, value_100)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l45_43479e4ff3_100 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_102 = local_t2p_l45_43479e4ff3_100
                            value_103 = value_102 < 2.0
                            value_104 = value_103
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_104:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l45_43479e4ff3_100
                                value_106 = value_105 == 0.0
                                if value_106:
                                    value_107 = "port1"
                                else:
                                    value_107 = "port2"
                                local_t2p_l46_1d7e83e9bb_107 = value_107
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l41_2e65edf862_63
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell("MessageChannel.prototype")
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l46_1d7e83e9bb_107
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell("get")
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l37_91a9f6584d_19
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l46_1d7e83e9bb_107
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                def value_119(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_120 = capture0.get()
                                        value_121 = _Cell(value_120)
                                        value_122 = capture1.get()
                                        value_123 = _Cell(value_122)
                                        return value_119(value_121, value_123)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c), (state, capture0, capture1,))
                                value_124 = _roots.keep(value_119(value_116, value_118))
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_110, value_111, value_113, value_114, value_125)
                                _stmt_stack[-1].append(value_126)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_127 = local_t2p_l45_43479e4ff3_100
                                local_t2p_l47_e24738c294_127 = value_127
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l45_43479e4ff3_100
                                value_130 = value_129 == 0.0
                                if value_130:
                                    value_131 = "onmessage"
                                else:
                                    value_131 = "onmessageerror"
                                local_t2p_l48_6e13c3f6c3_131 = value_131
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l42_cf6373f4d7_69
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("MessagePort.prototype")
                                _stmt_stack[-1].append(value_135)
                                value_136 = local_t2p_l48_6e13c3f6c3_131
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell("get")
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l37_91a9f6584d_19
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = local_t2p_l47_e24738c294_127
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                def value_143(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_144 = capture0.get()
                                        value_145 = _Cell(value_144)
                                        value_146 = capture1.get()
                                        value_147 = _Cell(value_146)
                                        return value_143(value_145, value_147)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f), (state, capture0, capture1,))
                                value_148 = _roots.keep(value_143(value_140, value_142))
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_134, value_135, value_137, value_138, value_149)
                                _stmt_stack[-1].append(value_150)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_151 = local_t2p_l42_cf6373f4d7_69
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = _Cell("MessagePort.prototype")
                                _stmt_stack[-1].append(value_153)
                                value_154 = local_t2p_l48_6e13c3f6c3_131
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell("set")
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l37_91a9f6584d_19
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l47_e24738c294_127
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                def value_161(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_162 = capture0.get()
                                        value_163 = _Cell(value_162)
                                        value_164 = capture1.get()
                                        value_165 = _Cell(value_164)
                                        return value_161(value_163, value_165)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a), (state, capture0, capture1,))
                                value_166 = _roots.keep(value_161(value_158, value_160))
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_152, value_153, value_155, value_156, value_167)
                                _stmt_stack[-1].append(value_168)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_169 = local_t2p_l45_43479e4ff3_100
                                value_170 = value_169 + 1.0
                                local_t2p_l45_43479e4ff3_100 = value_170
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
                value_171 = local_t2p_l42_cf6373f4d7_69
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("MessagePort.prototype")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell("start")
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("value")
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l37_91a9f6584d_19
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                def value_178(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_179 = capture0.get()
                        value_180 = _Cell(value_179)
                        return value_178(value_180)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c), (state, capture0,))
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
                value_184 = local_t2p_l42_cf6373f4d7_69
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("MessagePort.prototype")
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("close")
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell("value")
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l37_91a9f6584d_19
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                def value_191(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_192 = capture0.get()
                        value_193 = _Cell(value_192)
                        return value_191(value_193)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8), (state, capture0,))
                value_194 = _roots.keep(value_191(value_190))
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_185, value_186, value_187, value_188, value_195)
                _stmt_stack[-1].append(value_196)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_197 = local_t2p_l42_cf6373f4d7_69
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("MessagePort.prototype")
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("postMessage")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("value")
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l37_91a9f6584d_19
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = local_t2p_l38_1ba6fabe56_23
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                def value_206(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_207 = capture0.get()
                        value_208 = _Cell(value_207)
                        value_209 = capture1.get()
                        value_210 = _Cell(value_209)
                        return value_206(value_208, value_210)
                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc), (state, capture0, capture1,))
                value_211 = _roots.keep(value_206(value_203, value_205))
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_198, value_199, value_200, value_201, value_212)
                _stmt_stack[-1].append(value_213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_214 = local_t2p_l38_1ba6fabe56_23
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell("MessageEvent")
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(True)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_215, value_216, value_217)
                _stmt_stack[-1].append(value_218)
                local_t2p_l49_dfa465f779_218 = value_218
                _roots.scopes[-1].append(local_t2p_l49_dfa465f779_218)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_220 = [_Cell(item) for item in ("data", "origin", "lastEventId", "source", "ports",)]
                        value_221 = _Vector(value_220, 5)
                        local_t2p_l50_a93244f920_221 = _roots.bind(_Cell(value_221))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_223 = _roots.keep(local_t2p_l50_a93244f920_221)
                    value_224 = value_223
                local_t2p_l51_495981ac44_224 = value_224
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_224)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l52_4223434bf1_225 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_227 = local_t2p_l52_4223434bf1_225
                            value_228 = local_t2p_l51_495981ac44_224
                            if value_228 is None:
                                raise PortableFault(1, None)
                            value_229 = value_228.get()
                            value_230 = len(value_229.cells)
                            value_231 = int(value_230) & ((1 << 64) - 1)
                            value_232 = float(value_231)
                            value_233 = value_227 < value_232
                            value_234 = value_233
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_234:
                            break
                        try:
                            try:
                                value_235 = local_t2p_l51_495981ac44_224
                                if value_235 is None:
                                    raise PortableFault(1, None)
                                value_236 = value_235.get()
                                value_237 = local_t2p_l52_4223434bf1_225
                                value_238 = value_237
                                if math.isnan(value_238):
                                    value_238 = 0
                                elif math.isinf(value_238):
                                    value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
                                else:
                                    value_238 = int(value_238)
                                value_239 = int(value_238) & ((1 << 64) - 1)
                                if value_239 < 0 or value_239 >= len(value_236.cells):
                                    raise PortableFault(1, None)
                                value_240 = value_236.cells[value_239].get()
                                local_t2p_l53_5fc9cb59f5_240 = value_240
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_242 = local_t2p_l49_dfa465f779_218
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell("MessageEvent.prototype")
                                _stmt_stack[-1].append(value_244)
                                value_245 = local_t2p_l53_5fc9cb59f5_240
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell("get")
                                _stmt_stack[-1].append(value_247)
                                value_248 = local_t2p_l37_91a9f6584d_19
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = local_t2p_l53_5fc9cb59f5_240
                                value_251 = _Cell(value_250)
                                _stmt_stack[-1].append(value_251)
                                def value_252(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_253 = capture0.get()
                                        value_254 = _Cell(value_253)
                                        value_255 = capture1.get()
                                        value_256 = _Cell(value_255)
                                        return value_252(value_254, value_256)
                                    return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423), (state, capture0, capture1,))
                                value_257 = _roots.keep(value_252(value_249, value_251))
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_243, value_244, value_246, value_247, value_258)
                                _stmt_stack[-1].append(value_259)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_260 = local_t2p_l52_4223434bf1_225
                                value_261 = value_260 + 1.0
                                local_t2p_l52_4223434bf1_225 = value_261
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
                value_262 = local_t2p_l37_91a9f6584d_19
                _roots.operands[0].append(value_262)
                return value_262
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

_linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55 = False
def fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55"
    global _linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55, unit_232313f05355, unit_6ae9d39a37b1, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l54_0591951947_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l54_0591951947_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("MessageEvent")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("message")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_10, value_11, value_12, value_13, value_14, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l57_b6d032597d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_19 = _Vector([], 0)
                        local_t2p_l58_6c79e4146d_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l58_6c79e4146d_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l59_1390630493_24 = value_24
                _roots.scopes[-1].append(local_t2p_l59_1390630493_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l59_1390630493_24
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsArrayFreeze_62734____27703d89c4(state, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l57_b6d032597d_17
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[3].get() if value_30._addressed & (1 << 3) else value_30._fields[3])
                _stmt_stack[-1].append(value_31)
                value_32 = value_31.tag
                value_33 = value_32 == 7
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l54_0591951947_0.get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l57_b6d032597d_17
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                        _stmt_stack[-1].append(value_39)
                        if value_39.tag != 7:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_41 = local_t2p_l57_b6d032597d_17
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                                        value_44 = local_t2p_l55_88de113ff7_1.get()
                                        value_45 = local_t2p_l59_1390630493_24
                                        value_46 = local_t2p_l56_3eec12e389_2.get()
                                        value_47 = Type_t2p_rt_browser_ports_ts_Message_1407____a9dd176f53(value_46, value_43, value_44, value_45)
                                        local_t2p_l60_9f8a8b22eb_47 = _roots.bind(_Cell(value_47))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_49 = _roots.keep(local_t2p_l60_9f8a8b22eb_47)
                                    value_50 = value_49
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _roots.keep(_Vector([value_51], 1))
                                local_t2p_l61_2f58a2b6a6_52 = _roots.bind(_Cell(value_52))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_54 = _roots.keep(local_t2p_l61_2f58a2b6a6_52)
                            value_55 = value_54
                        if not isinstance(value_36, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_36.check(state._heap, value_40, 1, "t2p: invalid weak-table handle")
                        value_36.set_entry(value_40, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l57_b6d032597d_17
                _roots.operands[0].append(value_56)
                return value_56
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

def fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_aeef11498f(state, local_t2p_l62_b3013a9588_0) -> bool:
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPortsRu_aeef11498f"
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[6].get() if value_6._addressed & (1 << 6) else value_6._fields[6])
                if value_7:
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
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l62_b3013a9588_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l63_db453540ac_12 = _roots.bind(_Cell(False))
            finally:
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
                            value_16 = local_t2p_l62_b3013a9588_0.get()
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l62_b3013a9588_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _roots.keep(local_t2p_l63_db453540ac_12)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            def value_25(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17(state, capture0, capture1)
                                def clone():
                                    value_26 = capture0.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = capture1.get()
                                    value_29 = _Cell(value_28)
                                    return value_25(value_27, value_29)
                                return _Function(fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17, invoke, clone, state._function_code(fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17), (state, capture0, capture1,))
                            value_30 = _roots.keep(value_25(value_22, value_24))
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_31 = value_20.invoke(value_30)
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
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            try:
                                value_32 = None
                                try:
                                    value_34 = local_t2p_l62_b3013a9588_0.get()
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    value_33 = value_35
                                except PortableFault as value_36:
                                    value_32 = value_36
                                    value_33 = None
                                if value_32 is not None:
                                    raise value_32
                                value_33._cell(6).value = False
                            finally:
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
                value_37 = local_t2p_l63_db453540ac_12.get()
                raise _Return(value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_13253882a4(state, local_t2p_l64_adcd6ff785_0) -> None:
    "Generated function: fn_t2p_rt_browser_ports_ts_jsBrowserPortsRe_13253882a4"
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
                if value_4:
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
                try:
                    local_t2p_l65_f9c133897b_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l65_f9c133897b_4
                            value_7 = local_t2p_l64_adcd6ff785_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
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
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l64_adcd6ff785_0.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l64_adcd6ff785_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l65_f9c133897b_4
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
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6(state, value_17, value_26)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = local_t2p_l65_f9c133897b_4
                                value_29 = value_28 + 1.0
                                local_t2p_l65_f9c133897b_4 = value_29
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
                value_30 = None
                try:
                    value_32 = local_t2p_l64_adcd6ff785_0.get()
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_31 = value_33
                except PortableFault as value_34:
                    value_30 = value_34
                    value_31 = None
                if value_30 is not None:
                    raise value_30
                value_31._cell(5).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = None
                try:
                    value_37 = local_t2p_l64_adcd6ff785_0.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                with _roots.heap.scope_context:
                    try:
                        value_40 = _Vector([], 0)
                        local_t2p_l66_5e235f308e_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l66_5e235f308e_40)
                    value_43 = value_42
                if value_35 is not None:
                    raise value_35
                value_36._cell(4).value = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = None
                try:
                    value_46 = local_t2p_l64_adcd6ff785_0.get()
                    _stmt_stack[-1].append(value_46)
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    _stmt_stack[-1].append(value_47)
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                with _roots.heap.scope_context:
                    try:
                        value_49 = _Vector([], 0)
                        local_t2p_l67_c324e1f797_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l67_c324e1f797_49)
                    value_52 = value_51
                if value_44 is not None:
                    raise value_44
                value_45._cell(2).value = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = None
                try:
                    value_55 = local_t2p_l64_adcd6ff785_0.get()
                    _stmt_stack[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                value_58 = _roots.keep(_WeakMap(state._heap))
                if value_53 is not None:
                    raise value_53
                value_54._cell(3).value = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = None
                try:
                    value_61 = local_t2p_l64_adcd6ff785_0.get()
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                with _roots.heap.scope_context:
                    try:
                        value_64 = _Vector([], 0)
                        local_t2p_l68_7c1e8a52bd_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l68_7c1e8a52bd_64)
                    value_67 = value_66
                if value_59 is not None:
                    raise value_59
                value_60._cell(1).value = value_67
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5, local_t2p_l75_8904cfc5f1_6):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d, unit_6ae9d39a37b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33da46ed721, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_44_041967f09d = True
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4, local_t2p_l74_dfd2936577_5, local_t2p_l75_8904cfc5f1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l70_df915044d4_1.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = local_t2p_l71_410ee583b3_2.get()
                value_13 = value_12
                if math.isnan(value_13):
                    value_13 = 0
                elif math.isinf(value_13):
                    value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
                else:
                    value_13 = int(value_13)
                value_14 = int(value_13) & ((1 << 64) - 1)
                if value_14 < 0 or value_14 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_15 = value_11.cells[value_14].get()
                local_t2p_l76_7abea40ec6_15 = value_15
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l76_7abea40ec6_15
                value_18 = value_17.tag
                value_19 = value_18 == 1
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l76_7abea40ec6_15
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_22)
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: browser noncallable EventHandler reporting needs its native callback diagnostic")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        _roots.operands[0].append(value_26)
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l76_7abea40ec6_15
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l70_df915044d4_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l75_8904cfc5f1_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_28, value_32, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l77_93acd82ba8_35 = value_35
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l77_93acd82ba8_35
                value_38 = value_37.tag
                value_39 = value_38 == 2
                value_40 = value_39
                if value_39:
                    value_41 = local_t2p_l77_93acd82ba8_35
                    if value_41.tag != 2:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    value_43 = not (value_42)
                    value_40 = value_43
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l69_b7c6e616fa_0.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l75_8904cfc5f1_6.get()
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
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
                        value_52 = value_49.cells[value_51].get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_47, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_53_e008eed285 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'MessageChannel': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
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

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_55_44061823ff"
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l83_8862fa430a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_ports_ts_fresh_2822____f149930e3b(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l84_b80febd6a6_13 = value_13
                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l83_8862fa430a_9
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l84_b80febd6a6_13
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                if value_15 is not None:
                    raise value_15
                value_16._cell(3).value = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l84_b80febd6a6_13
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = local_t2p_l83_8862fa430a_9
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                if value_23 is not None:
                    raise value_23
                value_24._cell(3).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l81_ac80d6242e_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = value_31.tag
                value_33 = value_32 == 7
                if value_33:
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l81_ac80d6242e_1.get()
                            if value_36.tag != 7:
                                raise PortableFault(1, None)
                            value_37 = value_36._read(0)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_35 = value_38
                        except PortableFault as value_39:
                            value_34 = value_39
                            value_35 = None
                        if value_34 is not None:
                            raise value_34
                        value_35._cell(9).value = True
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
                value_40 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    try:
                        value_44 = local_t2p_l81_ac80d6242e_1.get()
                        value_45 = local_t2p_l83_8862fa430a_9
                        value_46 = local_t2p_l84_b80febd6a6_13
                        value_47 = Type_t2p_rt_browser_ports_ts_Channel_1247____0d49b55fb7(value_44, value_45, value_46)
                        local_t2p_l85_d19e62c43f_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l85_d19e62c43f_47)
                    value_50 = value_49
                value_51 = value_43.capacity
                try:
                    value_43.cells.append(_Cell(value_50))
                    value_52 = len(value_43.cells)
                    value_43.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                    if value_43.capacity != value_51:
                        value_43.owner = object()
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
                value_53 = local_t2p_l81_ac80d6242e_1.get()
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_61_a041ecd5ca = True
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Illegal constructor")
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_62_6e5073b21d = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'MessagePort': Illegal constructor")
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

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_65_9cdce16a6c"
    with state._heap.frame(state, (local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l90_7eadb0def4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l92_887e886a3b_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_channel_2211____7166b73661(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l94_457d2acd90_9 = value_9
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l91_73f9084c56_1.get()
                value_12 = value_11 == "port1"
                if value_12:
                    value_14 = local_t2p_l94_457d2acd90_9
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_13 = value_18
                else:
                    value_19 = local_t2p_l94_457d2acd90_9
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    _stmt_stack[-1].append(value_23)
                    value_13 = value_23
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

def fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f(state, local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_67_10655e392f"
    with state._heap.frame(state, (local_t2p_l95_83189293b8_0, local_t2p_l96_15cb31a92e_1, local_t2p_l97_710aa6b62f_2, local_t2p_l98_fb80d8a83a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l95_83189293b8_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l97_710aa6b62f_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l96_15cb31a92e_1.get()
                value_14 = value_13
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_16 = value_12.cells[value_15].get()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_69_0cb31d663a = True
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l101_11840e347f_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l103_c6600a5705_9 = value_9
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l103_c6600a5705_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l100_b145b592de_1.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l102_cfdbf1cea5_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_ports_ts_handler_3685____0820a00dfb(state, value_15, value_17, value_19, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_71_9663a83a9c = True
    with state._heap.frame(state, (local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l104_7e36effbcb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l105_94afa48e74_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l107_4e12ac27c8_8 = value_8
                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l104_7e36effbcb_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l107_4e12ac27c8_8
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_ports_ts_start_3276____cf83ccf965(state, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, local_t2p_l110_ea352cdc7a_2):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_73_ed7c36eed8 = True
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
                value_8 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l111_90fcc95819_8 = value_8
                _roots.scopes[-1].append(local_t2p_l111_90fcc95819_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l108_d9cd7b3475_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l108_d9cd7b3475_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l111_90fcc95819_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_ports_ts_close_3373____08d11ea9a6(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc, unit_15889def3e77, unit_557cc4ea44b0, unit_8e554d95005e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_75_c1ecf719fc = True
    with state._heap.frame(state, (local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l114_c1b047f1d0_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_port_1989____50b907789e(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l116_1b5eaeac14_9 = value_9
                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_ports_ts_open_2716____07880016e8(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l117_eddef7ff3e_13 = "Failed to execute 'postMessage' on 'MessagePort': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l115_7d3eede67d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l117_eddef7ff3e_13
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_16, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l115_7d3eede67d_3.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 > 1.0
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l115_7d3eede67d_3.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = 1.0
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
                    value_33 = value_32.tag
                    value_34 = value_33 != 0
                    value_27 = value_34
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("t2p: browser port transfer/options need their original WebIDL protocol")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        raise _Return(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l116_1b5eaeac14_9
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l116_1b5eaeac14_9
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                    value_44 = value_43 < 0.0
                    value_40 = value_44
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_45)
                        raise _Return(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l116_1b5eaeac14_9
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                value_48 = (value_47._fields[3].get() if value_47._addressed & (1 << 3) else value_47._fields[3])
                local_t2p_l118_0f6ac37989_48 = value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l115_7d3eede67d_3.get()
                _stmt_stack[-1].append(value_50)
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
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageWrite_8_3e9bd0a505(state, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l119_ee62bc8e3f_56 = value_56
                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l119_ee62bc8e3f_56
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                _stmt_stack[-1].append(value_59)
                value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                value_61 = not (value_60)
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l119_ee62bc8e3f_56
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                        value_65 = value_64 == "Cannot clone object of unsupported type."
                        if value_65:
                            _stmt_stack.append([])
                            try:
                                value_66 = _Cell("t2p: browser host-object clone diagnostics need their original interface")
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_66)
                                _stmt_stack[-1].append(value_67)
                                raise _Return(value_67)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l113_2af19f2002_1.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("DataCloneError")
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l117_eddef7ff3e_13
                        value_72 = local_t2p_l119_ee62bc8e3f_56
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                        value_75 = value_71 + value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_69, value_70, value_76)
                        _stmt_stack[-1].append(value_77)
                        raise _Thrown("_exception_e18b50ad06c684", value_77, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l116_1b5eaeac14_9
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                value_81 = value_80
                if not value_80:
                    value_82 = local_t2p_l116_1b5eaeac14_9
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    _stmt_stack[-1].append(value_83)
                    value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                    value_85 = local_t2p_l118_0f6ac37989_48
                    value_86 = value_84 != value_85
                    value_81 = value_86
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_87)
                        raise _Return(value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l112_d2555c70f0_0.get()
                _stmt_stack[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _stmt_stack[-1].append(value_89)
                value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                _stmt_stack[-1].append(value_90)
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _stmt_stack[-1].append(value_91)
                with _roots.heap.scope_context:
                    try:
                        value_92 = local_t2p_l118_0f6ac37989_48
                        value_93 = local_t2p_l119_ee62bc8e3f_56
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                        value_96 = Type_t2p_rt_browser_ports_ts_Packet_1331____cdca034404(value_92, value_95)
                        local_t2p_l120_83e9545801_96 = _roots.bind(_Cell(value_96))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = _roots.keep(local_t2p_l120_83e9545801_96)
                    value_99 = value_98
                value_100 = value_91.capacity
                try:
                    value_91.cells.append(_Cell(value_99))
                    value_101 = len(value_91.cells)
                    value_91.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                    if value_91.capacity != value_100:
                        value_91.owner = object()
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
                value_102 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_103)
                raise _Return(value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_87_07dc890423 = True
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, local_t2p_l124_90f030d837_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l123_b768544202_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_ports_ts_message_2451____99495fea09(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l125_dfc203f750_9 = value_9
                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l122_6062ad4e09_1.get()
                value_12 = value_11 == "data"
                if value_12:
                    value_14 = local_t2p_l125_dfc203f750_9
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                    _stmt_stack[-1].append(value_16)
                    value_13 = value_16
                else:
                    value_17 = local_t2p_l122_6062ad4e09_1.get()
                    value_18 = value_17 == "ports"
                    if value_18:
                        value_20 = local_t2p_l125_dfc203f750_9
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                        _stmt_stack[-1].append(value_22)
                        value_19 = value_22
                    else:
                        value_23 = local_t2p_l122_6062ad4e09_1.get()
                        value_24 = value_23 == "source"
                        if value_24:
                            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_26)
                            value_25 = value_26
                        else:
                            value_27 = local_t2p_l122_6062ad4e09_1.get()
                            value_28 = value_27 == "origin"
                            if value_28:
                                value_30 = local_t2p_l125_dfc203f750_9
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                value_29 = value_32
                            else:
                                value_29 = ""
                            value_33 = _Cell(value_29)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_25 = value_34
                        value_19 = value_25
                    value_13 = value_19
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

_linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17 = False
def fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1):
    "Generated function: fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17"
    global _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17, unit_15889def3e77, unit_978244ecfe9e, unit_b33da46ed721, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17:
        from pcc_js.runtime.units.runtime_source import message_clone_1b7daa221e as unit_15889def3e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_ports_ts_t2p_static_fn_96_bffc2b6d17 = True
    with state._heap.frame(state, (local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
            except (_Return, _Thrown) as _stmt_error:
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
                value_4 = -(1.0)
                local_t2p_l128_3a025aedb1_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l129_56603719a4_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l129_56603719a4_5
                            value_8 = local_t2p_l126_a538c967b7_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_7 < value_14
                            value_16 = value_15
                            if value_15:
                                value_17 = local_t2p_l128_3a025aedb1_4
                                value_18 = value_17 < 0.0
                                value_16 = value_18
                            value_19 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l126_a538c967b7_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l126_a538c967b7_0.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[4].get() if value_25._addressed & (1 << 4) else value_25._fields[4])
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l129_56603719a4_5
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_23.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_23.cells[value_35].get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                                if value_38:
                                    try:
                                        value_39 = local_t2p_l129_56603719a4_5
                                        local_t2p_l128_3a025aedb1_4 = value_39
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
                                value_40 = local_t2p_l129_56603719a4_5
                                value_41 = value_40 + 1.0
                                local_t2p_l129_56603719a4_5 = value_41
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
                value_42 = local_t2p_l128_3a025aedb1_4
                value_43 = value_42 < 0.0
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_44)
                        raise _Return(value_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l126_a538c967b7_0.get()
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                value_47 = (value_46._fields[4].get() if value_46._addressed & (1 << 4) else value_46._fields[4])
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = local_t2p_l128_3a025aedb1_4
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_48.cells):
                    raise PortableFault(1, None)
                value_52 = value_48.cells[value_51].get()
                local_t2p_l130_57da4bd172_52 = value_52
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_52)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_54 = _Vector([], 0)
                        local_t2p_l131_8161343142_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l131_8161343142_54)
                    value_57 = value_56
                local_t2p_l132_5f21fb8a24_57 = value_57
                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l133_93c8fd8dd5_58 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_60 = local_t2p_l133_93c8fd8dd5_58
                            value_61 = local_t2p_l126_a538c967b7_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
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
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l133_93c8fd8dd5_58
                                value_71 = local_t2p_l128_3a025aedb1_4
                                value_72 = value_70 != value_71
                                if value_72:
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l132_5f21fb8a24_57
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l126_a538c967b7_0.get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                                        _stmt_stack[-1].append(value_77)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l133_93c8fd8dd5_58
                                        value_80 = value_79
                                        if math.isnan(value_80):
                                            value_80 = 0
                                        elif math.isinf(value_80):
                                            value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                        else:
                                            value_80 = int(value_80)
                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                        if value_81 < 0 or value_81 >= len(value_78.cells):
                                            raise PortableFault(1, None)
                                        value_82 = value_78.cells[value_81].get()
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = value_74.capacity
                                        try:
                                            value_74.cells.append(_Cell(value_82))
                                            value_84 = len(value_74.cells)
                                            value_74.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                                            if value_74.capacity != value_83:
                                                value_74.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_85 = local_t2p_l133_93c8fd8dd5_58
                                value_86 = value_85 + 1.0
                                local_t2p_l133_93c8fd8dd5_58 = value_86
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
                value_87 = None
                try:
                    value_89 = local_t2p_l126_a538c967b7_0.get()
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    value_88 = value_90
                except PortableFault as value_91:
                    value_87 = value_91
                    value_88 = None
                value_92 = local_t2p_l132_5f21fb8a24_57
                if value_87 is not None:
                    raise value_87
                value_88._cell(4).value = value_92
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_93 = local_t2p_l126_a538c967b7_0.get()
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                value_97 = local_t2p_l130_57da4bd172_52
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                value_100 = value_99
                if math.isnan(value_100):
                    value_100 = 0
                elif math.isinf(value_100):
                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                else:
                    value_100 = int(value_100)
                value_101 = int(value_100) & ((1 << 64) - 1)
                if value_101 < 0 or value_101 >= len(value_96.cells):
                    raise PortableFault(1, None)
                value_102 = value_96.cells[value_101].get()
                local_t2p_l134_a802cd0be7_102 = value_102
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_102)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l126_a538c967b7_0.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l130_57da4bd172_52
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106.get()
                _stmt_stack[-1].append(value_107)
                value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_15889def3e77.fn_t2p_rt_message_clone_ts_jsMessageRead_10_8fd8f20d67(state, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("")
                _stmt_stack[-1].append(value_112)
                value_113 = fn_t2p_rt_browser_ports_ts_jsBrowserMessage_85e24aec55(state, value_105, value_111, value_112)
                _stmt_stack[-1].append(value_113)
                local_t2p_l135_096085a258_113 = value_113
                _roots.scopes[-1].append(local_t2p_l135_096085a258_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l127_ca7e0756c7_1.get()
                _stmt_stack[-1].append(value_115)
                if value_115 is None:
                    raise PortableFault(1, None)
                value_115.value = True
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    try:
                        _stmt_stack.append([])
                        try:
                            value_118 = local_t2p_l134_a802cd0be7_102
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            _stmt_stack[-1].append(value_119)
                            value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l135_096085a258_113
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            def value_124():
                                def invoke():
                                    return unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
                                def clone():
                                    return value_124()
                                return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f), (state, ))
                            value_125 = _roots.keep(value_124())
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_df473f9670(state, value_121, value_123, value_126)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_117:
                        raise
                except BaseException as value_117:
                    value_116 = value_117
                if not isinstance(value_116, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_116):
                            _stmt_stack.append([])
                            try:
                                value_128 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_117:
                        value_116 = value_117
                if value_116 is not None:
                    raise value_116
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_129)
                raise _Return(value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_ports_ts_noMessages_1774__4fd08fc8ac(state):
    "Generated function: fn_t2p_rt_browser_ports_ts_noMessages_1774__4fd08fc8ac"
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
